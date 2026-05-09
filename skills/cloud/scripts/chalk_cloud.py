#!/usr/bin/env python3
"""chalk_cloud — read and write the chalk repo via the GitHub REST API.

Used by the chalk:cloud claude.ai Skill so the persona can author content
without a local clone. All output is JSON except read-exercise (raw markdown).

Subcommands:
  list-courses
  list-exercises   --course <slug> [--week N]
  read-exercise    --id <id>
  create-exercise  --input <path-to-input.json>
  status

Auth: reads CHALK_GITHUB_TOKEN from env. Token is never printed.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REPO = "caputventi/chalk"
BRANCH = "main"
API = "https://api.github.com"
COMMIT_AUTHOR = {"name": "chalk-cloud", "email": "chalk@caputventi.com"}

SCRIPT_DIR = Path(__file__).resolve().parent


def out(payload: dict) -> None:
    print(json.dumps(payload, ensure_ascii=False))


def fail(code: str, message: str = "", **extra) -> None:
    out({"ok": False, "error": code, "message": message, **extra})
    sys.exit(1)


def token() -> str:
    t = os.environ.get("CHALK_GITHUB_TOKEN", "").strip()
    if not t:
        fail(
            "no_token",
            "CHALK_GITHUB_TOKEN is not set. Add it to Project Instructions or export it.",
        )
    return t


def gh(method: str, path: str, body: dict | None = None) -> tuple[int, dict | list | bytes]:
    url = path if path.startswith("http") else f"{API}{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, method=method, data=data)
    req.add_header("Authorization", f"Bearer {token()}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "chalk-cloud")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if "application/json" in ctype:
                return resp.status, json.loads(raw.decode())
            return resp.status, raw
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8", errors="replace")
        try:
            payload = json.loads(body_text)
        except Exception:
            payload = {"message": body_text[:200]}
        return e.code, payload
    except urllib.error.URLError as e:
        fail("network", f"GitHub unreachable: {sanitize(str(e.reason))}")
    except Exception as e:  # pragma: no cover
        fail("network", sanitize(str(e)))


def sanitize(msg: str) -> str:
    """Strip any accidental token leak before printing."""
    t = os.environ.get("CHALK_GITHUB_TOKEN", "")
    if t and t in msg:
        msg = msg.replace(t, "[REDACTED]")
    return msg


def gh_error(status: int, payload) -> None:
    msg = payload.get("message", "") if isinstance(payload, dict) else str(payload)
    if status == 401:
        fail("bad_token", "GitHub rejected the token (401). Regenerate or check scopes.")
    if status == 403:
        fail("forbidden", f"GitHub returned 403. Check token scopes (Contents: read+write). Detail: {sanitize(msg)}")
    if status == 404:
        fail("not_found", sanitize(msg))
    fail("github", f"GitHub returned {status}: {sanitize(msg)}")


# ---------- helpers ----------

def get_file(path: str) -> tuple[str, str] | None:
    """Returns (text, sha) or None if not found."""
    enc_path = urllib.parse.quote(path)
    status, payload = gh("GET", f"/repos/{REPO}/contents/{enc_path}?ref={BRANCH}")
    if status == 404:
        return None
    if status >= 400:
        gh_error(status, payload)
    if not isinstance(payload, dict):
        fail("github", "Unexpected contents response shape")
    content = payload.get("content", "")
    text = base64.b64decode(content).decode("utf-8")
    return text, payload["sha"]


def list_dir(path: str) -> list[dict]:
    enc_path = urllib.parse.quote(path)
    status, payload = gh("GET", f"/repos/{REPO}/contents/{enc_path}?ref={BRANCH}")
    if status == 404:
        return []
    if status >= 400:
        gh_error(status, payload)
    return payload if isinstance(payload, list) else []


def parse_frontmatter(md: str) -> dict:
    """Tiny YAML frontmatter parser — handles flat scalar values only.

    Sufficient for course config and exercise frontmatter at the level we read.
    Lists and nested mappings are read as raw strings.
    """
    if not md.startswith("---"):
        return {}
    end = md.find("\n---", 3)
    if end == -1:
        return {}
    block = md[3:end].strip("\n")
    out: dict = {}
    current_key = None
    current_list: list | None = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if current_list is not None and line.startswith("  - "):
            current_list.append(line[4:].strip().strip('"'))
            continue
        current_list = None
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val == "":
            current_key = key
            current_list = []
            out[key] = current_list
            continue
        if val.startswith('"') and val.endswith('"'):
            val = val[1:-1]
        elif val.lower() in ("true", "false"):
            val = val.lower() == "true"
        else:
            try:
                val = int(val)
            except ValueError:
                pass
        out[key] = val
    return out


# ---------- subcommands ----------

def cmd_list_courses(_args) -> None:
    courses = []
    for entry in list_dir("courses"):
        if entry["type"] != "dir":
            continue
        slug = entry["name"]
        cfg = get_file(f"courses/{slug}/config.md")
        if not cfg:
            continue
        fm = parse_frontmatter(cfg[0])
        courses.append({
            "slug": slug,
            "name": fm.get("name", slug),
            "code": fm.get("code", ""),
            "role": fm.get("role", ""),
        })
    courses.sort(key=lambda c: c["slug"])
    out({"ok": True, "courses": courses})


def cmd_list_exercises(args) -> None:
    course = args.course
    week = args.week
    entries = list_dir(f"courses/{course}/exercises")
    items = []
    for e in entries:
        if e["type"] != "file" or not e["name"].endswith(".md"):
            continue
        text, _sha = get_file(e["path"])  # type: ignore[misc]
        fm = parse_frontmatter(text)
        if week is not None and fm.get("week") != week:
            continue
        items.append({
            "id": fm.get("id", e["name"][:-3]),
            "title": fm.get("title", ""),
            "topic": fm.get("topic", ""),
            "week": fm.get("week"),
            "status": fm.get("status", ""),
            "type": fm.get("type", ""),
        })
    items.sort(key=lambda x: (x.get("week") or 0, x["id"]))
    out({"ok": True, "course": course, "exercises": items})


def cmd_read_exercise(args) -> None:
    course = infer_course_from_id(args.id)
    if not course:
        fail("bad_input", f"Cannot infer course slug from id: {args.id}")
    found = get_file(f"courses/{course}/exercises/{args.id}.md")
    if not found:
        fail("not_found", f"No exercise with id {args.id}")
    sys.stdout.write(found[0])


def infer_course_from_id(ex_id: str) -> str:
    """Exercise ids are <course-slug>-w<week>-<n> or <course-slug>-<topic>-<n>."""
    m = re.match(r"^([a-z0-9]+(?:-[a-z0-9]+)*?)-(?:w\d+|[a-z]+)-\d+$", ex_id)
    if m:
        return m.group(1)
    parts = ex_id.split("-")
    return parts[0] if parts else ""


def cmd_create_exercise(args) -> None:
    try:
        with open(args.input, "r", encoding="utf-8") as f:
            spec = json.load(f)
    except FileNotFoundError:
        fail("bad_input", f"Input file not found: {args.input}")
    except json.JSONDecodeError as e:
        fail("bad_input", f"Input JSON invalid: {e}")

    required = ("id", "course", "title", "topic", "week", "problem_md", "solution_md")
    for k in required:
        if k not in spec or spec[k] in (None, ""):
            fail("bad_input", f"Missing required field: {k}")

    course = spec["course"]
    ex_id = spec["id"]
    md_path = f"courses/{course}/exercises/{ex_id}.md"
    viewer_path = f"courses/{course}/viewers/{ex_id}.html"

    if not args.replace:
        if get_file(md_path) is not None:
            fail("exists", f"{md_path} already exists. Pass --replace to overwrite.", path=md_path)
        if get_file(viewer_path) is not None:
            fail("exists", f"{viewer_path} already exists. Pass --replace to overwrite.", path=viewer_path)

    # Build the markdown body.
    md = compose_markdown(spec)

    # Build the viewer HTML.
    sys.path.insert(0, str(SCRIPT_DIR))
    from render_viewer import render_viewer  # noqa: E402

    html = render_viewer(spec)

    # Single tree commit with both files.
    sha = commit_files(
        [
            (md_path, md),
            (viewer_path, html),
        ],
        message=spec.get("commit_message") or default_commit_message(spec),
    )

    out({
        "ok": True,
        "id": ex_id,
        "course": course,
        "commit_sha": sha[:7],
        "commit_url": f"https://github.com/{REPO}/commit/{sha}",
        "actions_url": f"https://github.com/{REPO}/actions",
        "viewer_url": f"https://chalk.caputventi.com/{ex_id}.html",
        "panel_url": f"https://chalk.caputventi.com/",
        "files": [md_path, viewer_path],
    })


def default_commit_message(spec: dict) -> str:
    title = (spec.get("title") or "").strip().lower()
    title = re.sub(r"[^a-z0-9åäö\s\-]", "", title)
    title = re.sub(r"\s+", " ", title).strip()
    title = re.sub(r"\s", "-", title)
    if title:
        return f"add {spec['id']} ({title})"
    return f"add {spec['id']}"


def compose_markdown(spec: dict) -> str:
    fm_lines = ["---"]
    fm_lines.append(f'id: "{spec["id"]}"')
    fm_lines.append(f'course: "{spec["course"]}"')
    fm_lines.append(f'title: "{escape_yaml(spec["title"])}"')
    fm_lines.append(f'topic: "{escape_yaml(spec["topic"])}"')
    methods = spec.get("methods") or []
    if methods:
        fm_lines.append("methods:")
        for m in methods:
            fm_lines.append(f'  - "{escape_yaml(m)}"')
    fm_lines.append(f'week: {int(spec["week"])}')
    fm_lines.append(f'source: "{escape_yaml(spec.get("source", ""))}"')
    fm_lines.append(f'date: "{spec.get("date", "")}"')
    if spec.get("type"):
        fm_lines.append(f'type: "{escape_yaml(spec["type"])}"')
    fm_lines.append(f'status: "{spec.get("status", "draft")}"')
    fm_lines.append(f'verified_against_answer_key: {str(bool(spec.get("verified_against_answer_key", False))).lower()}')
    fm_lines.append("---")
    body = ["", "## Problem", "", spec["problem_md"].rstrip(), "", "## Solution", "", spec["solution_md"].rstrip(), ""]
    if spec.get("method_notes_md"):
        body += ["## Method notes", "", spec["method_notes_md"].rstrip(), ""]
    return "\n".join(fm_lines) + "\n" + "\n".join(body)


def escape_yaml(s: str) -> str:
    return (s or "").replace("\\", "\\\\").replace('"', '\\"')


def commit_files(files: list[tuple[str, str]], message: str) -> str:
    """Create one tree commit on main containing all (path, content) entries.

    Returns the new commit SHA.
    """
    # 1. Get current head ref.
    status, ref = gh("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
    if status >= 400:
        gh_error(status, ref)
    parent_sha = ref["object"]["sha"]
    # 2. Get current tree sha from the parent commit.
    status, parent_commit = gh("GET", f"/repos/{REPO}/git/commits/{parent_sha}")
    if status >= 400:
        gh_error(status, parent_commit)
    base_tree = parent_commit["tree"]["sha"]
    # 3. Create blobs and a new tree.
    tree_entries = []
    for path, content in files:
        status, blob = gh("POST", f"/repos/{REPO}/git/blobs", {
            "content": base64.b64encode(content.encode("utf-8")).decode(),
            "encoding": "base64",
        })
        if status >= 400:
            gh_error(status, blob)
        tree_entries.append({
            "path": path,
            "mode": "100644",
            "type": "blob",
            "sha": blob["sha"],
        })
    status, tree = gh("POST", f"/repos/{REPO}/git/trees", {
        "base_tree": base_tree,
        "tree": tree_entries,
    })
    if status >= 400:
        gh_error(status, tree)
    # 4. Create commit pointing at new tree.
    status, commit = gh("POST", f"/repos/{REPO}/git/commits", {
        "message": message,
        "tree": tree["sha"],
        "parents": [parent_sha],
        "author": COMMIT_AUTHOR,
        "committer": COMMIT_AUTHOR,
    })
    if status >= 400:
        gh_error(status, commit)
    # 5. Move ref forward.
    status, updated = gh("PATCH", f"/repos/{REPO}/git/refs/heads/{BRANCH}", {
        "sha": commit["sha"],
        "force": False,
    })
    if status >= 400:
        gh_error(status, updated)
    return commit["sha"]


def cmd_status(_args) -> None:
    status, ref = gh("GET", f"/repos/{REPO}/git/ref/heads/{BRANCH}")
    if status >= 400:
        gh_error(status, ref)
    head_sha = ref["object"]["sha"]
    status, commit = gh("GET", f"/repos/{REPO}/git/commits/{head_sha}")
    if status >= 400:
        gh_error(status, commit)
    last_msg = commit["message"].splitlines()[0] if commit.get("message") else ""

    status, runs = gh("GET", f"/repos/{REPO}/actions/runs?branch={BRANCH}&per_page=1")
    latest_run = None
    if status < 400 and isinstance(runs, dict) and runs.get("workflow_runs"):
        r = runs["workflow_runs"][0]
        latest_run = {
            "name": r.get("name"),
            "status": r.get("status"),
            "conclusion": r.get("conclusion"),
            "html_url": r.get("html_url"),
            "created_at": r.get("created_at"),
        }

    out({
        "ok": True,
        "head_sha": head_sha[:7],
        "head_message": last_msg,
        "latest_run": latest_run,
        "panel_url": "https://chalk.caputventi.com/",
        "actions_url": f"https://github.com/{REPO}/actions",
    })


# ---------- argparse ----------

def main() -> None:
    p = argparse.ArgumentParser(prog="chalk_cloud")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list-courses").set_defaults(fn=cmd_list_courses)

    le = sub.add_parser("list-exercises")
    le.add_argument("--course", required=True)
    le.add_argument("--week", type=int, default=None)
    le.set_defaults(fn=cmd_list_exercises)

    re_ = sub.add_parser("read-exercise")
    re_.add_argument("--id", required=True)
    re_.set_defaults(fn=cmd_read_exercise)

    ce = sub.add_parser("create-exercise")
    ce.add_argument("--input", required=True, help="Path to JSON spec file.")
    ce.add_argument("--replace", action="store_true", help="Overwrite if files exist.")
    ce.set_defaults(fn=cmd_create_exercise)

    sub.add_parser("status").set_defaults(fn=cmd_status)

    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
