---
name: session-prep
description: "Prepare whiteboard-ready exercise session materials for a course you're teaching. Triggers on 'prep week N', 'prepare next session', 'session prep', 'övningsförberedelse', 'prepare exercises', 'next övning', or any mention of preparing teaching materials. Use when the assistant needs to produce whiteboard solutions, answer keys, or proof breakdowns for an exercise session."
---

# Session prep

Builds complete materials for an exercise session of a course where the user is the exercise leader (övningsledare / TA). Course-scoped — each course gets its own session-prep folder.

## Working directory

Commands assume cwd is the chalk repo root.

## How it works

1. Read `courses/<slug>/notes/TEACHING-PLAN.md` (or wherever the teaching plan lives).
2. Determine which session(s) to prep — from user input, or the next upcoming based on today's date.
3. Present a session summary first (see below).
4. **Ask the user to supply the actual problem text** — photos of the textbook pages or typed text. Never guess or reconstruct.
5. Once problems are provided, generate complete session materials.
6. Save to `courses/<slug>/session-prep/week-<NN>.md`.

## Session summary (always show first)

```
## Vecka NN — [Topic]

**Avsnitt:** [textbook sections, e.g. 1.1-1.2]

**Demouppgifter (to solve on board):**
- Session 1: [list]
- Session 2: [list]

**Rekommenderade uppgifter (students work on their own):**
- [list from teaching plan]
```

Then ask for the problem text.

## Supplying problem text

For scanned textbooks, the model can't extract text. Get the problems in by:

- The user takes photos or screenshots of the relevant pages
- Pastes or drags images into the conversation
- Or types the problem text out

**Never invent or reconstruct problem statements.** If problems haven't been provided yet, ask:

> "Kan du skicka bilder på demouppgifterna ([list]) från boken så löser jag dem?"

## Directory structure

Per course:

| Path | Contents |
|------|----------|
| `courses/<slug>/notes/TEACHING-PLAN.md` | Weekly schedule with topics, demo problems, recommended problems |
| `courses/<slug>/materials/` | Lecture notes, past exams, problem sets |
| `courses/<slug>/notes/` | Theory lists, proof lists, exam analysis |
| `courses/<slug>/session-prep/` | Output directory for generated materials |

## Step-by-step

### 1. Pick the target week

- "prep week 14" → prep week 14
- "prepare next session" → calculate next upcoming session from today's date and the teaching plan
- Always confirm before generating

### 2. Read the teaching plan

Extract for the target week:
- Topics covered
- Lecture references
- Demo problems
- Recommended problems
- Textbook sections

### 3. Gather context

Read relevant lecture notes from `courses/<slug>/materials/`. Cross-check with past exams to flag exam relevance.

### 4. Generate demo problem solutions

For each demo problem, produce a whiteboard-ready solution:

```
### Problem X.Y.Z

**Topic:** [e.g., Convergence of series]
**Textbook:** Section X.Y, page Z

**Problem statement:**
[Exact problem text as supplied by the user — never guess]

**Solution (whiteboard steps):**

**Step 1:** [Clear, large-print-friendly step]
[Brief explanation of why]

**Step 2:** ...

**Answer:** [boxed/highlighted final answer]

**Key concept:** [One sentence: what this problem teaches]

**Common mistakes:**
- [Mistake 1]
- [Mistake 2]

**If students ask:**
- [Anticipated question and short answer]
```

Whiteboard guidelines:
- Steps large enough to be clear on a whiteboard (no dense algebra)
- Each step is one logical move
- State which theorem/rule is being applied at each step
- Use the same notation as the lecture notes
- Highlight where students typically go wrong

### 5. Solve recommended problems

Same format, can be slightly more compact since they're not for the board. The user uses these as an answer key and to help students who get stuck. Ask for problem text in a second batch after demos.

### 6. Good to know

After all problems are solved, add a section with:
- Concepts that came up in recommended problems but weren't covered in demos
- Patterns students should notice across the problems
- Common pitfalls specific to this week's topic
- Exam relevance notes

### 7. Proof breakdown (if applicable)

Check the proof list for proofs related to this week's topic. Present in "building steps" format:

```
### Proof: [Name]

**Statement (Sats):** [Formal statement]

**Building the proof:**

**Setup:** [What we start with, what we want to show]

**Step 1 — [Name]**
[Mathematical step]
*Why:* [Intuition]

**Step 2 — [Name]** ...

**Conclusion:** [How the pieces come together]

**Memory aid:** [Short way to remember the structure]

**Common exam format:** [How this typically appears on the exam]
```

### 8. Session game plan

At the top of the file, include a time plan:

```
## Session Plan

**Week NN — [Topic]**
**Sessions:** [day] [date] [time], [day] [date] [time]

### Session 1 ([duration])
| Time | Activity | Notes |
|------|----------|-------|
| HH:MM-HH:MM | Brief recap of lecture topics | Connect to what they heard |
| HH:MM-HH:MM | Demo problem 1 | [ref] — [key concept] |
| HH:MM-HH:MM | Demo problem 2 | [ref] — [key concept] |
| HH:MM-HH:MM | Student work time | Circulate, help with recommended |
```

Distribute demo problems sensibly — foundational/easier first.

## Output format

Save to `courses/<slug>/session-prep/week-<NN>.md` (zero-padded).

```markdown
# Vecka NN — [Main Topic]

## Översikt

**Avsnitt:** [textbook sections]

**Demouppgifter:**
- Session 1: [list]
- Session 2: [list]

**Rekommenderade uppgifter:** [list]

## Session plan
[Time plan]

## Exam relevance
[Past exam problems on this topic]

## Demouppgifter (whiteboard solutions)
[Full whiteboard-ready solutions]

## Rekommenderade uppgifter (full solutions)
[Complete solutions]

## Proof: [Name] (if applicable)
[Building steps]

## Good to know
[Patterns, pitfalls, exam tips]

## Notes
[Any extra tips, edge cases]
```

## Edge cases

- **No teaching plan yet:** Offer to draft a template based on the course PM PDF.
- **No demo problems for a week:** Suggest practice problems from past exams on the same topic.
- **Exam prep week:** Shift focus to past exam walkthroughs.
- **Single problem request:** Solve just that problem in whiteboard format.

## Quick reference

- `prep week NN` — full prep for week NN
- `prepare next session` — auto-detect and prep the next upcoming
- `solve problem X.Y.Z` — single problem in whiteboard format
- `proof [name]` — just the proof breakdown
- `what's next week` — show topics without full prep
