---
name: config
description: "Add a new course to chalk or update an existing course's configuration. Triggers on: 'add a course', 'new course', 'configure course', 'set up a course', 'add course to panel', 'update course config', 'lägg till kurs', 'ny kurs', 'konfigurera kurs', or any mention of adding/configuring courses."
---

# Config

Set up new courses or update existing course configurations.

## Working directory

Commands assume cwd is the chalk repo root.

## Adding a new course

Walk the user through, one piece at a time:

1. Course name and code (e.g., "Linear Algebra", "MVE035")
2. Slug — short identifier, lowercase, no spaces (e.g., "linalg")
3. Role — `student` or `teaching`
4. Period — start and end dates
5. Exam — date, duration, total points, pass threshold
6. Schedule — days, times, type (lecture / exercise / lab)
7. Topics per week (optional, can be added later)
8. Custom widgets (optional — e.g., `proof-tracker`)

Then:
1. Create `courses/<slug>/config.md` with the YAML frontmatter below.
2. Create `courses/<slug>/exercises/`, `courses/<slug>/materials/`, `courses/<slug>/notes/`.
3. Rebuild the panel: `python3 generator/build.py`.
4. Show the updated panel.

## Config format

```yaml
---
name: "Course Name"
code: "CODE123"
slug: "slug"
role: "student"
period:
  start: "YYYY-MM-DD"
  end: "YYYY-MM-DD"
exam:
  date: "YYYY-MM-DD"
  duration: "4h"
  total_points: 50
  pass_threshold: 25
schedule:
  - day: "Mon"
    time: "10:00-11:45"
    type: "lecture"
topics:
  - week: 1
    name: "Introduction"
    dates: "Jan 20-24"
widgets: []
---
```

## Updating a course

Read the existing `courses/<slug>/config.md`, edit, rebuild the panel.
