#!/usr/bin/env python3
"""Build a side-by-side image vs sidecar-markdown verification page.

Scans every course's `materials/raw_images/` folder. Pairs each `IMG_*.jpg`
with its `IMG_*.md` sidecar transcription. Emits a single HTML page where
each image and its transcription render side-by-side, so you can scan
quickly and spot OCR errors before they propagate into solutions.

Output: output/verify-transcriptions.html

Workflow note:
  Run after creating or updating any sidecar in raw_images/. Then open the
  page, eyeball each row, and either tick "verified" in the sidecar
  frontmatter or fix the transcription.
"""

from __future__ import annotations

import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSES_DIR = ROOT / "courses"
OUTPUT_DIR = ROOT / "output"
OUTPUT_FILE = OUTPUT_DIR / "verify-transcriptions.html"


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Tiny YAML-ish frontmatter parser. Only handles flat key: value."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    fm_text = text[4:end]
    body = text[end + 5:]
    fm: dict = {}
    for line in fm_text.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        fm[key.strip()] = value.strip().strip('"')
    return fm, body


def collect_pairs() -> list[dict]:
    rows: list[dict] = []
    for course_dir in sorted(COURSES_DIR.iterdir()):
        raw_images = course_dir / "materials" / "raw_images"
        if not raw_images.is_dir():
            continue
        course_slug = course_dir.name
        for img in sorted(raw_images.glob("IMG_*.jpg")):
            sidecar = img.with_suffix(".md")
            fm: dict = {}
            body = ""
            if sidecar.exists():
                fm, body = parse_frontmatter(sidecar.read_text())
            rel_sidecar = sidecar.relative_to(ROOT) if sidecar.exists() else None
            # Embed image as base64 data URI so the page is self-contained
            img_b64 = base64.b64encode(img.read_bytes()).decode("ascii")
            rows.append({
                "course": course_slug,
                "name": img.stem,
                "image_path": f"data:image/jpeg;base64,{img_b64}",
                "sidecar_path": f"../{rel_sidecar.as_posix()}" if rel_sidecar else None,
                "frontmatter": fm,
                "body": body,
                "has_sidecar": sidecar.exists(),
                "verified": fm.get("verified_against_answer_key", ""),
            })
    return rows


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Transcription verification</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {delimiters: [
    {left: '$$', right: '$$', display: true},
    {left: '$', right: '$', display: false}
  ]})"></script>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: 'Inter', -apple-system, sans-serif; background: #FAFAF8; color: #1E1E2E; line-height: 1.6; padding: 32px 24px 80px; }
  .page { max-width: 1400px; margin: 0 auto; }
  h1 { font-size: 1.75rem; font-weight: 700; letter-spacing: -0.02em; margin-bottom: 6px; }
  .subtitle { color: #6B7280; font-size: 0.9rem; margin-bottom: 32px; }
  .row { background: white; border-radius: 12px; box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 1px 2px rgba(0,0,0,0.06); margin-bottom: 24px; overflow: hidden; }
  .row-header { padding: 14px 24px; border-bottom: 1px solid #E5E7EB; display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
  .row-id { font-family: 'JetBrains Mono', monospace; font-weight: 600; font-size: 0.95rem; }
  .row-meta { color: #6B7280; font-size: 0.8rem; }
  .badge { display: inline-flex; align-items: center; gap: 4px; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; padding: 3px 9px; border-radius: 20px; }
  .badge-verified { color: #0D9488; background: rgba(13,148,136,0.1); }
  .badge-pending { color: #F59E0B; background: rgba(245,158,11,0.1); }
  .badge-missing { color: #EF4444; background: rgba(239,68,68,0.1); }
  .pair { display: grid; grid-template-columns: 1fr 1fr; gap: 0; }
  .image-cell, .text-cell { padding: 20px 24px; }
  .image-cell { border-right: 1px solid #E5E7EB; background: #F9FAFB; display: flex; align-items: flex-start; justify-content: center; }
  .image-cell img { max-width: 100%; height: auto; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
  .text-cell { font-size: 0.92rem; }
  .text-cell h2 { font-size: 1.05rem; font-weight: 600; margin: 16px 0 8px; color: #1E1E2E; }
  .text-cell h3 { font-size: 0.95rem; font-weight: 600; margin: 14px 0 6px; color: #4F46E5; }
  .text-cell ul { padding-left: 22px; margin: 6px 0; }
  .text-cell li { margin: 4px 0; }
  .text-cell p { margin: 8px 0; }
  .text-cell code { font-family: 'JetBrains Mono', monospace; background: rgba(79,70,229,0.06); padding: 1px 5px; border-radius: 4px; font-size: 0.85em; }
  .text-cell .katex-display { margin: 10px 0; }
  .empty { color: #9CA3AF; font-style: italic; padding: 40px 0; text-align: center; }
  @media (max-width: 1000px) {
    .pair { grid-template-columns: 1fr; }
    .image-cell { border-right: none; border-bottom: 1px solid #E5E7EB; }
  }
</style>
</head>
<body>
<div class="page">
  <h1>Transcription verification</h1>
  <div class="subtitle">Compare each photo against its sidecar .md. Tick <code>verified_against_answer_key</code> in frontmatter once confirmed.</div>
  __ROWS__
</div>
<script>
  const data = __DATA__;
  const container = document.querySelector('.page');
  data.forEach(row => {
    const wrap = document.createElement('div');
    wrap.className = 'row';
    let badge;
    if (!row.has_sidecar) {
      badge = '<span class="badge badge-missing">no sidecar</span>';
    } else if (row.verified && row.verified !== '' && row.verified !== 'false') {
      badge = '<span class="badge badge-verified">verified</span>';
    } else {
      badge = '<span class="badge badge-pending">needs review</span>';
    }
    const meta = row.frontmatter.contains ? row.frontmatter.contains : (row.frontmatter.page || '');
    wrap.innerHTML = `
      <div class="row-header">
        <div>
          <div class="row-id">${row.course} / ${row.name}</div>
          <div class="row-meta">${meta}</div>
        </div>
        ${badge}
      </div>
      <div class="pair">
        <div class="image-cell"><img src="${row.image_path}" alt="${row.name}"></div>
        <div class="text-cell">${row.has_sidecar ? marked.parse(row.body) : '<div class="empty">No sidecar transcription yet.</div>'}</div>
      </div>
    `;
    container.appendChild(wrap);
  });
  if (window.renderMathInElement) {
    renderMathInElement(document.body, {delimiters: [
      {left: '$$', right: '$$', display: true},
      {left: '$', right: '$', display: false}
    ]});
  }
</script>
</body>
</html>
"""


def status_rank(row: dict) -> int:
    """Sort order: 0 = missing sidecar, 1 = pending review, 2 = verified."""
    if not row["has_sidecar"]:
        return 0
    v = row["verified"]
    if v and v != "false":
        return 2
    return 1


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = collect_pairs()
    rows.sort(key=lambda r: (status_rank(r), r["course"], r["name"]))
    payload = json.dumps(rows, ensure_ascii=False)
    html = HTML_TEMPLATE.replace("__ROWS__", "").replace("__DATA__", payload)
    OUTPUT_FILE.write_text(html, encoding="utf-8")
    verified = sum(1 for r in rows if r["verified"] and r["verified"] != "false")
    pending = sum(1 for r in rows if r["has_sidecar"] and not (r["verified"] and r["verified"] != "false"))
    missing = sum(1 for r in rows if not r["has_sidecar"])
    print(f"Verification page generated: {OUTPUT_FILE}")
    print(f"  {len(rows)} images total")
    print(f"  {verified} verified, {pending} pending, {missing} missing sidecar")


if __name__ == "__main__":
    main()
