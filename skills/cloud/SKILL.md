---
name: cloud
description: "Read and write the chalk repo from anywhere via the GitHub API — the bridge that lets you author exercises and check panel status from the iOS Claude app, no local clone needed. Triggers on: 'add exercise', 'create exercise', 'new exercise', 'list exercises', 'what's on week N', 'lägg till uppgift', 'lägg till demo', 'skapa övning', 'visa uppgifter', 'panel status', 'deploy status', 'last commit', 'ny uppgift', 'kör panelen i molnet', 'mat-d vecka N', 'pde week N', and any phrasing about authoring or inspecting course content from a phone. Loads alongside chalk:persona — persona shapes voice, this skill does the work."
---

# chalk:cloud

The cloud-shaped half of chalk. Same authoring surface as the local `chalk:exercises` skill, but every read/write goes through the GitHub REST API against `caputventi/chalk` on the `main` branch. Push to `main` triggers the existing deploy Action, which rebuilds and rsyncs the panel to `https://chalk.caputventi.com`.

Use this skill **only** when there is no local clone available — typically the iOS Claude app, or claude.ai web on a borrowed machine. On a desktop with the repo cloned, use `chalk:exercises` instead.

## Token

The skill needs `CHALK_GITHUB_TOKEN` — a fine-grained PAT scoped to `caputventi/chalk` only, with **Contents: read+write** and **Metadata: read**.

Resolution order:

1. `os.environ['CHALK_GITHUB_TOKEN']` if already set.
2. A line `CHALK_GITHUB_TOKEN=ghp_...` visible in the conversation context (typically Project Instructions). If found, export it before running any subcommand:
   ```bash
   export CHALK_GITHUB_TOKEN=ghp_...
   ```
3. If neither, ask the user once. Tell them to add it to Project Instructions for next time. Point them at `setup.md` in this skill bundle for the exact PAT-creation steps.

Never echo the token. Never store it on disk. Errors from the CLI are already sanitized.

## Working surface

A single bundled CLI at `${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py`. All output is JSON except `read-exercise` (raw markdown). Always run with `python3`.

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py list-courses
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py list-exercises --course mat-d
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py list-exercises --course mat-d --week 17
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py read-exercise --id mat-d-w16-01
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py create-exercise --input /tmp/spec.json
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py create-exercise --input /tmp/spec.json --replace
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py status
```

For the full create-exercise input shape and error codes, read [reference.md](reference.md). For one-time PAT setup, see [setup.md](setup.md).

## Workflow — creating an exercise

The phone-side flow runs short. Do not skip steps.

1. **Identify the target.** Course slug + week. If unsure, run `list-courses` and confirm.
2. **Pick the next id.** Run `list-exercises --course <slug> --week <N>`. The next id is `<slug>-w<N>-<NN>` where NN is the smallest unused two-digit number. Show the user the id you'll use.
3. **Collect content from the user.** You need: `title`, `topic`, `methods[]`, `source`, `problem_md`, `solution_md`, optional `method_notes_md`. For the viewer: `problem_html`, `intuition_html`, `steps[]`, optional `callout_html`, optional `theorem_html`, `formal_html`. The model authors the HTML fragments. KaTeX delimiters `$...$` and `$$...$$` go directly inside the HTML — do not wrap them.
4. **Default `status` to `draft`.** Mobile-authored exercises start as drafts unless the user explicitly says "publish", "klar att publicera", "lägg upp som demo", or similar. Drafts are exempt from the viewer-required check in `build.py`, so a draft with a viewer is also fine.
5. **Default `verified_against_answer_key` to `false`.** Only set true if the user has the answer key in front of them and confirms the result matches.
6. **Write the spec to a temp file** with `Write` (claude.ai sandbox supports filesystem write at `/tmp/`):
   ```bash
   /tmp/chalk-cloud-spec.json
   ```
7. **Confirm with the user.** Show id, title, topic, week, commit message. Wait for explicit "yes" / "ja". Never push without confirmation.
8. **Run create-exercise.** On success, return the commit SHA, Actions URL, viewer URL, panel URL. The Action rebuilds the panel automatically — do not poll.
9. **Tell the user where to look.** Single short reply: "Pushed `mat-d-w17-01`. Action running at `<actions_url>`. Viewer will be at `<viewer_url>` in about a minute."

## Workflow — listing / reading

Plain calls. No confirmation. Format results in the persona's voice.

For "what's on week N" or "vad har vi för uppgifter på vecka N":

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py list-exercises --course mat-d --week 17
```

Group output by status (`finalized`, `draft`, anything else) before showing.

For "panel status":

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/chalk_cloud.py status
```

Report the head SHA, the latest Action's `conclusion` (or `status` if it's still running), and the panel URL. Don't dump the raw JSON.

## Hard rules

- Never branch. All commits go to `main`.
- Never overwrite an existing exercise without `--replace`, and never use `--replace` without explicit user confirmation in chat.
- Never include a personal name in commit messages, frontmatter, or any committed file.
- Never include AI-fingerprint phrases in commit messages: no `Co-Authored-By:`, no "Generated with Claude Code", no emojis.
- Never invent SVG. If a step doesn't have user-supplied `svg_markup`, render the step without a visual block. The user can add SVG later from a desktop.
- Never commit anything outside `courses/<slug>/exercises/` and `courses/<slug>/viewers/`. Course config, generator, deploy infra, and proofs are out of scope.
- If the panel-design skill is available alongside, follow it for any HTML you author. If not, the bundled template already conforms.

## Out of scope (v2)

`update-exercise`, `create-proof-viewer` with auto-SVG, course config edits, materials uploads. If the user asks for any of those, say it's a desktop-only operation for now and offer to do it next time they're at a real keyboard.
