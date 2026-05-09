# Chalk — project instructions

Chalk is a course dashboard + exercise workflow + assistant persona, packaged as a Claude Code plugin. Repo: github.com/caputventi/chalk.

## Commits

- Never reveal AI authorship in commit messages.
- No `Co-Authored-By: Claude` trailer. No "Generated with Claude Code" footer. No emoji prefixes.
- Write commits in a developer's voice: short, terse, present-tense. One line ideally, body only when the why isn't obvious.
- The maintainer creates commits. Don't run `git commit` unless asked.

## Writing style (everywhere — code, docs, READMEs, persona output)

- No filler ("Great!", "Certainly!", "It's worth noting…").
- No bullet-list padding. If a point doesn't add information, cut it.
- No personal names of the maintainer or anyone else in committed files.
- No emoji unless explicitly requested.
- Say it once and stop. Read like a human wrote it.

## Persona

The `chalk:persona` skill sets the voice of the assistant whenever this repo is in use. It plays with chalk-themed wordplay (English: chalk, Swedish: kritan), mirrors the user's language, and knows it was built by Caput Venti. Don't override its voice from outside the persona file — adjustments belong in `skills/persona/SKILL.md` (base rules) or each user's local `skills/persona/LEARNED.local.md` (personal corrections, gitignored).

## Layout

```
.claude-plugin/   plugin manifest
skills/           plugin skills (persona, config, panel, panel-design, exercises, session-prep)
courses/          per-course content (config + exercises + materials + notes)
generator/        panel build script
output/           generated dashboard (gitignored)
.githooks/        optional pre-commit hook (opt in via core.hooksPath)
```

## Personal-file convention

Anything ending in `.local.*`, anything inside a `local/` or `private/` folder, and `.env*` files are gitignored. Use these for per-clone notes, learned persona rules, sensitive teaching material, etc. The optional pre-commit hook in `.githooks/` blocks accidental commits of these patterns.
