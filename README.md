# Chalk

A course dashboard, an exercise workflow, and a chalk-themed assistant — all in one Claude Code plugin.

Built by [Caput Venti](https://caputventi.com).

## Install

```bash
git clone https://github.com/caputventi/chalk.git
cd chalk
./bootstrap.sh
```

`bootstrap.sh` registers the plugin with Claude Code and installs Python dependencies for the dashboard generator. If you'd rather do it manually:

```bash
# inside Claude Code
/plugin marketplace add .
/plugin install chalk@.

# in a terminal
pip install -r requirements.txt
```

## What's in the box

| Skill | What it does |
|---|---|
| `chalk:persona` | Sets the assistant's voice when working in this repo. Bilingual SV/EN, plays with chalk wordplay, mirrors your language. |
| `chalk:config` | Add a new course or update an existing one. |
| `chalk:exercises` | Work through course exercises conversationally and save the finalized solutions. |
| `chalk:panel` | Open or rebuild the dashboard. |
| `chalk:panel-design` | Design system reference for anyone editing the dashboard HTML/CSS. |
| `chalk:session-prep` | Build whiteboard-ready prep materials for an exercise teaching session. |

## Use it

```text
> add a new course
> work through PDE week 14
> show panel
> prep next session
```

## Layout

```
courses/<slug>/
  config.md            course metadata
  exercises/           one .md per finalized exercise
  materials/           PDFs, problem sets, answer keys
  notes/               teaching plans, scratch notes
generator/build.py     rebuilds output/panel.html
output/                generated, gitignored
skills/                the six chalk skills
```

## Personal vs shared

Anything that ends in `.local.*`, lives in a `local/` or `private/` folder, or starts with `.env` is gitignored. Use this for personal notes, the persona's `LEARNED.local.md` rule file, or sensitive course material.

For an extra safety net, opt into the pre-commit hook:

```bash
git config core.hooksPath .githooks
```

## Deploy (optional)

Host your panel as a read-only web page at your own subdomain — works on phone, iPad, Chromebook, anything with a browser.

One-time setup (Cloudflare DNS + nginx vhost on a VPS): see [`deploy/chalk.caputventi.com.nginx.conf`](deploy/chalk.caputventi.com.nginx.conf).

After that, push a new build any time:

```bash
./deploy.sh
```

Override the defaults via env vars: `CHALK_VPS_USER`, `CHALK_VPS_HOST`, `CHALK_VPS_PATH`, `CHALK_URL`.

## Adding a course

```text
> add a new course
```

Or copy `courses/mat-d/` as a template and edit `config.md`.

## License

MIT.
