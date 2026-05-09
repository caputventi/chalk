---
name: exercises
description: "Work through course exercises conversationally and store finalized solutions. Triggers on: 'exercise', 'solve', 'work through', 'practice', 'problem set', 'math problem', 'school problem', 'study session', 'finalize exercise', 'lös uppgift', 'jobba igenom', 'övningsuppgift', or any mention of working through course exercises. Also triggers on 'show panel', 'rebuild panel', 'update panel'."
---

# Exercises

Work through exercises conversationally, then save the finalized solution as structured markdown. The dashboard surfaces stored exercises per course.

## Working directory

Commands assume cwd is the chalk repo root (folder with `.claude-plugin/`, `generator/`, `courses/`).

## MANDATORY checklist — every finalized exercise

An exercise is **not done** until every item below is true:

- [ ] **Problem text is real, not reconstructed.** Source is either a photo (with sidecar in `materials/raw_images/IMG_*.md`) or text the user typed. Never invent or fill gaps from a session-prep summary.
- [ ] **Transcription is verified.** `verify-transcriptions.html` was rebuilt and the problem's sidecar has `verified_against_answer_key: true`.
- [ ] **Answer key exists for the chapter.** `materials/answer-key-kapN.md` is present and transcribed. If missing, stop and build it first from facit photos — no solving until the answer key exists.
- [ ] **Solution cross-checked against the answer key.** If your answer doesn't match, re-read the problem image and flag the mismatch explicitly. Never silently override the book.
- [ ] **Exercise markdown saved** at `courses/<slug>/exercises/<id>.md` with full YAML frontmatter including `verified_against_answer_key`.
- [ ] **HTML viewer generated** at `output/<id>.html` following the `chalk:panel-design` skill's Viewer Layout. Before writing any viewer file, **load `chalk:panel-design`** to get the template, tokens, and SVG rules. Do not freestyle the HTML.
- [ ] **Panel rebuilt.** `python3 generator/build.py` run; output shows the new exercise count.
- [ ] **Build warnings reviewed.** If `build.py` reports any exercise .md without a matching .html viewer, fix it before finishing.

If asked something like "start on week 17 exercises", **do not batch-generate files**. Work one problem at a time through the checklist, finalize, then move to the next.

## Layout

```
courses/<slug>/
  config.md             course metadata
  exercises/
    <id>.md             one file per exercise (YAML frontmatter + content)
  materials/
    answer-key-kapN.md  per-chapter answer keys (transcribed from book)
    raw_images/         photos of textbook pages with .md sidecars
    *.pdf               problem sets, kurs-PM, etc.
  notes/                teaching plans, scratch notes
generator/
  build.py              regenerates output/panel.html
output/
  panel.html            auto-generated, always up to date
  <id>.html             per-exercise viewer pages
```

## Exercise file format

```markdown
---
id: "pde-w14-01"
course: "pde"
title: "Heat equation with Dirichlet BCs"
topic: "Heat equation"
methods:
  - "Separation of variables"
  - "Fourier series"
week: 14
source: "Problem set 3, problem 2"
date: "YYYY-MM-DD"
status: "finalized"
verified_against_answer_key: true
---

## Problem

[Problem statement here, with LaTeX math]

## Solution

[Step-by-step solution]

## Method notes

- **Technique:** [name]
- **Key insight:** [the unlock]
- **Watch out:** [common pitfall]
```

### ID convention

Format: `<course-slug>-w<week>-<number>` — e.g. `pde-w14-01`, `mat-d-w13-03`.

If week doesn't apply, use topic: `pde-fourier-01`.

## Conversational workflow

### 1. Identify what to work on

- Which course? Read configs if unsure.
- Which problems? Week, topic, or specific reference.
- Does the user have the problem text, or do they need to provide it?

Check `courses/<slug>/materials/` for problem statements. If a PDF is present, use the Read tool. If text extraction fails (scanned PDF), ask for a photo or typed text. Never guess.

Also check `courses/<slug>/materials/` for any `answer-key-*.md`. Answer keys are plain text extracted from book photos. Use them as a cross-check after solving each problem.

#### Raw image transcription (one-time read)

Photos of textbook pages live in `courses/<slug>/materials/raw_images/`. **Read each image at most once.** After viewing, immediately write a sidecar markdown with the same basename so future operations use text and never re-load the binary.

```
materials/raw_images/
  IMG_5025.jpg          the photo
  IMG_5025.md           transcription (created the first time you read the image)
```

Sidecar format:

```markdown
---
source_image: IMG_5025.jpg
page: "Book name, p. NNN"
contains: "Ö3.4, Ö3.5, Ö3.6"
transcribed: "YYYY-MM-DD"
verified_against_answer_key: true
compiled_to: "../answer-key-kapN.md"
---

# IMG_5025 — short label

[Verbatim transcription of every problem or answer on the page, with full LaTeX math.]
```

Rules:
- One sidecar per image. Same basename, `.md` extension, same folder.
- Sidecar is the source of truth from then on.
- Keep the original image. Never delete it.
- If a sidecar already exists when an image is mentioned, read the sidecar first.

#### Verify transcriptions side-by-side (mandatory)

After creating or updating any sidecar, rebuild the verification page:

```bash
python3 generator/build_verify.py
```

This generates `output/verify-transcriptions.html`. Open it via Claude Preview (`preview_start` with name `chalk-panel`, then navigate to `/verify-transcriptions.html`) and ask the user to scan it before solving.

### 2. Work through it conversationally

Do NOT dump a full solution immediately:

1. **Restate the problem first, verbatim.** Always start by transcribing the problem exactly, with all integration limits, exponents, coefficients, and signs. OCR mangles subscripts and superscripts; this is the safety net.
2. **Sanity-check against the answer key.** If your answer doesn't match, the most likely cause is a misread problem statement — re-examine the image before assuming the book is wrong.
3. **Ask how the user wants to approach it,** or suggest one and ask.
4. **Work through it step by step,** checking in at decision points.
5. **If they get stuck,** give a hint rather than the answer.
6. **If they want the full solution,** provide it with clear method annotations.

The goal is learning, not just answers.

#### Transcription checklist (per problem)

Before solving, confirm:
- Integration limits (signs and fractions like π/2 vs π/4)
- All exponents
- Coefficients and constants
- Denominators (x²+1 vs x²+2)
- Symmetric intervals (often a hint that the answer is 0 for odd integrands)

Flag any ambiguous characters explicitly.

### 3. Generate a viewer file (mandatory)

> **Before writing any HTML:** load the `chalk:panel-design` skill. It contains the design tokens, viewer layout, step-card structure, and SVG illustration spec. Don't improvise.

For every exercise, generate a standalone HTML viewer at `output/<id>.html`.

Structure (full spec in `chalk:panel-design` under **Viewer layout**):

```
[Header: title, badge, meta]
[Problem card — exact statement as transcribed from the book]
[Intuition card — prose explanation, the "why"]
[Step cards — one per key step, with SVG visual where it helps]
[Callout — the critical insight or common mistake]
─────────────────────────────
[Formal content — full solution OR proof exactly as in the book]
```

The Problem card must appear before Intuition. It's the reader's safety net — any mismatch between transcription and book is visible immediately.

After generating the file, open it in Claude Preview and take a screenshot.

### 4. Finalize and store

When the exercise is done and the user confirms it's good:

1. Compose the exercise markdown.
2. Save to `courses/<slug>/exercises/<id>.md`.
3. Rebuild the panel: `python3 generator/build.py`.
4. Confirm what was saved.

Trigger phrases: "finalize", "save this", "store it", "done with this one", "looks good, save it".

If the user doesn't explicitly finalize, ask: "This looks complete. Want me to save it to the panel?"

### 5. Rebuild panel

```bash
python3 generator/build.py
```

Then `preview_start` with name `chalk-panel` and `preview_screenshot` to show.

## Panel commands

- "show panel" / "open panel" — start Claude Preview, take a screenshot
- "rebuild panel" — run `build.py` without adding exercises, then show
- "what's in the panel" — list stored exercises by course
- "panel status" — count per course, last update time

## Batch mode

If the user says "do all of week 14's exercises", work through them one by one. After each is confirmed, save it. Don't try to finalize everything at once.

## Method notes guidelines

Capture for future review:
- Which technique was used and why
- Key insights that made the problem click
- Common pitfalls or mistakes to avoid
- Connections to other topics
- Exam relevance if applicable

## Math notation

LaTeX throughout: inline `$...$`, display `$$...$$`. The panel renders math with KaTeX.

## Edge cases

- **Photo of a problem:** Read it, transcribe into the exercise file.
- **Multi-part problem (a, b, c):** Store as one exercise file with all parts.
- **Revisit a stored exercise:** Read it, discuss, update if needed.
- **Course config doesn't exist yet:** Offer to create one (`chalk:config`).
