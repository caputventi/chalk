---
name: panel
description: "Display, rebuild, and report on the chalk course dashboard. Triggers on: 'show panel', 'open panel', 'rebuild panel', 'panel status', 'serve panel', 'open dashboard', 'exercise panel', 'show exercises', 'what exercises do I have', 'show dashboard', 'visa panelen', 'bygg om panelen'."
---

# Panel

Show and manage the course dashboard.

## Working directory

All commands assume the working directory is the chalk repo root (the folder containing `.claude-plugin/`, `generator/`, `courses/`). If the user is somewhere else, ask them to `cd` into the chalk repo first, or detect it by searching parents for `.claude-plugin/plugin.json`.

## Commands

### Show panel / open panel

1. Start Claude Preview: `preview_start` with name `chalk-panel`, serving the `output/` directory.
2. Navigate to `http://localhost:8347/panel.html` (or whichever port preview returns).
3. Take a screenshot to show in chat.

If `output/panel.html` doesn't exist, run rebuild first.

### Rebuild panel

```bash
python3 generator/build.py
```

Then show the panel.

### Panel status

Report:
- Each course with its exercise count (count files in `courses/*/exercises/`).
- Last build time (stat `output/panel.html`).
- Total exercises across all courses.

## Layout reference

- Generator: `generator/build.py`
- Output: `output/panel.html` (gitignored)
- Courses: `courses/<slug>/`
