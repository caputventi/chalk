# chalk:cloud — reference

Detailed flow, input shapes, and error handling. Loaded from SKILL.md when needed.

## create-exercise — input JSON shape

The CLI reads a JSON file. Compose it in the sandbox, write to `/tmp/chalk-cloud-spec.json`, then run:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py create-exercise --input /tmp/chalk-cloud-spec.json
```

### Required fields

| Field | Type | Notes |
|---|---|---|
| `id` | string | Format `<course-slug>-w<NN>-<NN>` or `<course-slug>-<topic>-<NN>`. Lowercase. |
| `course` | string | Course slug (e.g. `mat-d`). Must exist as `courses/<slug>/`. |
| `title` | string | Human-readable title. Goes to frontmatter and `<h1>`. |
| `topic` | string | Short topic phrase. Used in viewer badge by default. |
| `week` | int | Course week number. |
| `problem_md` | string | Markdown body for the `## Problem` section in the .md file. |
| `solution_md` | string | Markdown body for the `## Solution` section in the .md file. |

### Optional fields

| Field | Type | Notes |
|---|---|---|
| `methods` | string[] | List of method names for frontmatter. |
| `source` | string | Book reference / problem set reference. |
| `date` | string | ISO date. Defaults to empty if omitted. |
| `type` | string | e.g. `demo`. |
| `status` | string | `draft` (default), `finalized`. |
| `verified_against_answer_key` | bool | Defaults to `false`. |
| `method_notes_md` | string | Adds a `## Method notes` section to the .md. |
| `commit_message` | string | Override the auto-generated message. Must follow CLAUDE.md rules. |
| `lang` | string | Viewer `<html lang="">`. Default `sv`. |
| `course_name` | string | Long course name shown in viewer meta. |
| `badge` | string | Custom badge text. Defaults to `topic`. |
| `meta` | string[] | Override the auto meta-line items. |
| `labels` | object | Override section labels. Keys: `problem`, `intuition`, `steps`, `callout`, `formal`, `prob_label`, `theorem_label`. |
| `problem_html` | string | HTML for the problem card body. |
| `intuition_html` | string | HTML for the intuition card body. |
| `steps` | array | Step cards. See below. |
| `callout_html` | string | HTML for the callout block. |
| `theorem_html` | string | HTML for the theorem block above the formal solution. |
| `formal_html` | string | HTML for the formal solution body, verbatim from the source. |

### Step shape

```json
{
  "title": "Symmetri + udda integrand = 0",
  "hint": "Stoppa och svara 0 om integranden är udda och intervallet symmetriskt.",
  "math": "\\int_{-2}^{2} x\\,dx = 0",
  "svg_markup": "<svg viewBox=\"0 0 560 200\">...</svg>",
  "visual_label": "Visualisering — area kompenseras",
  "caption": "Negativ del kompenserar positiv."
}
```

All fields optional except `title`. `math` is a raw LaTeX expression — no `$$` delimiters; the renderer wraps it. `svg_markup` is inserted verbatim inside `.visual-block`. Skip the visual entirely by omitting `svg_markup`.

### KaTeX in HTML fragments

Inside `problem_html`, `intuition_html`, `callout_html`, `theorem_html`, `formal_html`: use `$...$` for inline math and `$$...$$` for display math. The page loads KaTeX auto-render which finds them. Never escape the `$` characters.

## Output shape

Successful create-exercise:

```json
{
  "ok": true,
  "id": "mat-d-w17-01",
  "course": "mat-d",
  "commit_sha": "a1b2c3d",
  "commit_url": "https://github.com/caputventi/chalk/commit/a1b2c3d4...",
  "actions_url": "https://github.com/caputventi/chalk/actions",
  "viewer_url": "https://chalk.caputventi.com/mat-d-w17-01.html",
  "panel_url": "https://chalk.caputventi.com/",
  "files": [
    "courses/mat-d/exercises/mat-d-w17-01.md",
    "courses/mat-d/viewers/mat-d-w17-01.html"
  ]
}
```

## Error codes

| Code | Meaning | Persona response |
|---|---|---|
| `no_token` | `CHALK_GITHUB_TOKEN` not set anywhere. | Ask the user to add the line to Project Instructions. Point at setup.md. |
| `bad_token` | GitHub returned 401. | Token expired / revoked. User regenerates. |
| `forbidden` | GitHub returned 403. | Likely missing scope. Ask user to recheck `Contents: read+write`. |
| `not_found` | Course / exercise / file missing. | Surface the missing thing, ask if user wants to create it. |
| `exists` | id collision on create. | Show the existing title, ask: pick a new id or `--replace`? |
| `bad_input` | JSON validation failed. | Re-author the input with the missing/invalid field. |
| `network` | GitHub unreachable. | One retry, then say sandbox network is flaky. |
| `github` | Any other GitHub error. | Show the sanitized message and stop. |

## list-courses output

```json
{
  "ok": true,
  "courses": [
    {"slug": "mat-d", "name": "Matematik del D", "code": "MVE740", "role": "teaching"},
    {"slug": "pde", "name": "Partial Differential Equations", "code": "...", "role": "student"}
  ]
}
```

## list-exercises output

```json
{
  "ok": true,
  "course": "mat-d",
  "exercises": [
    {"id": "mat-d-w16-01", "title": "Bestämda integraler av polynom", "topic": "Bestämda integraler", "week": 16, "status": "finalized", "type": "demo"}
  ]
}
```

## status output

```json
{
  "ok": true,
  "head_sha": "a1b2c3d",
  "head_message": "add mat-d-w17-01 (riemann-summor)",
  "latest_run": {
    "name": "Build and deploy chalk",
    "status": "completed",
    "conclusion": "success",
    "html_url": "https://github.com/caputventi/chalk/actions/runs/...",
    "created_at": "2026-05-09T10:23:00Z"
  },
  "panel_url": "https://chalk.caputventi.com/",
  "actions_url": "https://github.com/caputventi/chalk/actions"
}
```

`latest_run` is `null` when the API list is empty. `status` can be `queued`, `in_progress`, or `completed`. `conclusion` is meaningful only when `status` is `completed`.

## Commit author

All commits made through this skill use:

```
chalk-cloud <chalk@caputventi.com>
```

This keeps the personal name out of the git history per CLAUDE.md.

## Token resolution code path

When the CLI starts, it reads `CHALK_GITHUB_TOKEN` from `os.environ`. If absent, every subcommand fails with `no_token` immediately — no GitHub call is attempted. Set it in the sandbox session before running:

```bash
export CHALK_GITHUB_TOKEN=ghp_xxx
```

The model is responsible for extracting the token from Project Instructions / conversation context and exporting it once. Do not invoke any subcommand with the token on the command line — exporting it makes it available to subsequent runs in the same shell without leaking via `ps` output.
