# chalk:cloud — design

A claude.ai Skill that lets the chalk persona author and read course content directly against the GitHub repo, with no local clone. The target user is on the iOS Claude app, but the skill works the same in claude.ai web.

## Why a separate skill

The existing chalk skills (`exercises`, `config`, `panel`, `panel-design`, `session-prep`) are filesystem-bound: they assume cwd is the chalk repo, run `python3 generator/build.py`, and expect a working tree. That's correct for desktop. It's useless from a phone.

`cloud` mirrors the read/write surface needed for on-the-go authoring, but routes every change through the GitHub REST API. Push to `main` fires the existing deploy Action; the user gets a live URL within a minute.

The two paths are deliberately disjoint. No code is shared. No fallback logic. Desktop uses the local skills, mobile uses cloud.

## Scope

In scope (v1):
- List courses, exercises.
- Read an exercise.
- Create an exercise: writes both `courses/<slug>/exercises/<id>.md` and `courses/<slug>/viewers/<id>.html` in one tree commit. Viewer is full panel-design layout (header → problem → intuition → step cards → callout → hr → formal section). SVG per step is opt-in.
- Status: latest commit on `main`, latest GitHub Actions run state, panel URL.

Out of scope (v2 or later):
- Proof viewers with auto-generated SVG.
- Updating existing exercises (read + modify + recommit).
- Course config edits.
- Materials uploads (PDFs, photos).
- Anything that changes `generator/`, workflows, deploy infrastructure.

## Runtime

claude.ai Skills run in a code execution VM with bash + python and network access to an allowlist that includes GitHub. No "tools" in the function-calling sense — the skill bundles a CLI (`scripts/chalk_cloud.py`) that the model invokes via bash. Each subcommand prints structured output the model parses.

## Auth

There is no native skill-secret store on claude.ai. The skill resolves the PAT in this order:

1. Environment variable `CHALK_GITHUB_TOKEN`.
2. Project Instructions or attached message context containing a line `CHALK_GITHUB_TOKEN=ghp_...`. The skill instructs the model to extract it once at session start and `export` it into the sandbox env.
3. Last-resort prompt in chat. Used only when the user hasn't set up the project. The skill explains how to add it to Project Instructions for next time.

The PAT is fine-grained, scoped to `caputventi/chalk` only, with **Contents: read+write** and **Metadata: read**. Nothing else.

The token is never echoed in skill output. GitHub error responses are sanitized before being shown.

## Commit and deploy

Every authoring operation is a single tree commit on `main` (no branching). The Action at `.github/workflows/deploy.yml` is already wired to push on `main` → builds → rsyncs to the VPS.

Commit author/committer is set on the API call:
- name: `chalk-cloud`
- email: `chalk@caputventi.com`

Commit message conventions (per `CLAUDE.md`):
- present tense, dev voice, lowercase
- no AI fingerprint, no `Co-Authored-By`, no "Generated with" footer
- one line is preferred; body only when the why isn't obvious

Examples:
- `add mat-d-w17-01 (riemann-summor demo)`
- `add pde-w14-03`

After commit success, the skill returns: commit SHA (short), Actions URL, viewer URL, panel URL. It does not poll the Action.

## Viewer rendering

`scripts/render_viewer.py` produces a full panel-design viewer from a small JSON input. The template at `scripts/templates/viewer.html.tmpl` carries:
- Inter + JetBrains Mono fonts, KaTeX CSS/JS via CDN
- Design tokens copied verbatim from `skills/panel-design/SKILL.md`
- Header / problem-card / intuition-card / step-card / callout / `<hr class="section-divider">` / formal-section structure

Inputs are HTML fragments (model-authored), not markdown. The templater slots them into the layout verbatim. KaTeX renders inline `$...$` and display `$$...$$` at page load — the model includes those delimiters directly in the HTML.

- `id`, `course_slug`, `title`, `topic`, `meta_subline`
- `problem_html` — content of the problem card
- `intuition_html` — content of the intuition card
- `steps[]`: each `{title, hint?, math?, svg_markup?, caption?}` (all strings; `math` is a LaTeX expression, no delimiters)
- `callout_html`
- `formal_html` — the verbatim formal solution

The corresponding `courses/<slug>/exercises/<id>.md` is written separately, in the existing markdown shape (frontmatter + `## Problem` / `## Solution` / `## Method notes`). For the .md, the model supplies plain markdown strings via the same JSON input under `problem_md`, `solution_md`, `method_notes_md?`.

SVG: when `svg_markup` is present, it goes inside `.visual-block` exactly as supplied. The renderer never invents SVGs. v1 expects the model (with the persona) to author SVG markup directly when it's worth doing — the same thing the desktop workflow asks of it.

## Idempotence and overwrite protection

`create_exercise`:
1. Reads the SHA of `courses/<slug>/exercises/<id>.md` and `viewers/<id>.html` if they exist.
2. If either exists, returns an `exists` error with the existing title — the model surfaces this and asks for a different id, or for an explicit "yes, replace".
3. On replace, the SHAs are passed back into the tree commit so GitHub does an update, not a duplicate-create.

`read_exercise` returns `not_found` on miss, no fallback.

## CLI surface

```
chalk_cloud.py list-courses                                      # JSON
chalk_cloud.py list-exercises --course <slug> [--week N]         # JSON
chalk_cloud.py read-exercise --id <id>                           # raw markdown
chalk_cloud.py create-exercise --input <path-to-input.json>      # JSON result
chalk_cloud.py status                                            # JSON
```

`create-exercise` takes a JSON file path rather than long argv strings — the model writes the JSON to a temp path, then invokes the CLI. This keeps shell quoting out of the loop.

Output is always JSON (except `read-exercise`, which prints raw markdown). On success, `{"ok": true, ...}`. On failure, `{"ok": false, "error": "<code>", "message": "<sanitized>"}`.

Error codes used by the model to decide what to say:
- `no_token` — PAT not found anywhere
- `bad_token` — GitHub returned 401
- `forbidden` — GitHub returned 403 (scope wrong)
- `not_found` — file/exercise/course missing
- `exists` — id already taken
- `bad_input` — JSON validation failed
- `network` — request failed
- `github` — any other GitHub error

## File layout

```
skills/cloud/
  SKILL.md                — entrypoint (claude.ai loads only the frontmatter at startup)
  DESIGN.md               — this file
  reference.md            — detailed flow for the model when the skill triggers
  setup.md                — PAT generation + Project setup walkthrough for the user
  scripts/
    chalk_cloud.py        — CLI: list-courses, list-exercises, read-exercise, create-exercise, status
    render_viewer.py      — panel-design templater
    templates/
      viewer.html.tmpl    — the base shell
```

Total bundle size: small. No third-party Python deps required (stdlib only — `urllib.request` for GitHub, `string.Template` for the viewer).

## Persona handoff

`chalk:persona` and `chalk:cloud` are two separate skills uploaded to claude.ai independently. They don't reference each other; the model loads both based on their descriptions:
- `persona` triggers on chalk topics → shapes voice.
- `cloud` triggers on create/list/publish/deploy/panel-status phrases (SV + EN) → does work.

When both are loaded, the persona's voice rules apply to whatever text the cloud skill returns. No coupling, no edits to the persona file.

## Failure modes the model has to handle

- **Token absent.** Skill prints `no_token`. Model asks the user to add `CHALK_GITHUB_TOKEN=...` to Project Instructions, gives the PAT-creation link.
- **Network blocked.** Skill prints `network`. Model says the sandbox can't reach GitHub right now and suggests retrying once.
- **id collision.** Skill prints `exists` with the existing title. Model surfaces both, asks whether to pick a new id or replace.
- **Validation failure.** Skill prints `bad_input` with the field name. Model fixes and retries.

## Testing approach

Skill-creator eval pass with two realistic mobile prompts:
1. "Lägg till en demouppgift för MAT-D vecka 17 om Riemann-summor. Problem: …"
2. "Vad har vi för uppgifter på vecka 18 i mat-d?"

The evaluator checks: persona voice intact, correct tools called, commit message style respects CLAUDE.md, viewer HTML conforms to panel-design tokens.
