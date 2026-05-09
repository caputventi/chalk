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

## Deploy

Host your panel as a read-only web page at your own subdomain — works on phone, iPad, Chromebook, anything with a browser.

**One-time setup**: Cloudflare DNS + nginx vhost on a VPS — see [`deploy/chalk.caputventi.com.nginx.conf`](deploy/chalk.caputventi.com.nginx.conf).

**Two ways to deploy** once that's wired:

- **From any push to `main`** (preferred): a GitHub Action ([`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)) builds the panel and rsyncs it to the VPS. Requires a single repo secret `CHALK_DEPLOY_KEY` (an SSH private key whose public half is in the deploy user's `authorized_keys`). Push from your laptop, push from your iPad — the site updates either way.
- **From your laptop, manual**: `./deploy.sh`. Useful for one-off testing without committing. Override defaults via env vars: `CHALK_VPS_USER`, `CHALK_VPS_HOST`, `CHALK_VPS_PATH`, `CHALK_URL`.

## Editing from a phone, iPad, or Chromebook

Once the GitHub Action is wired, all you need on a tablet is a way to push to GitHub. Three reasonable options:

- **Working Copy** (iOS): a proper native git client — clone the repo, edit any file, commit, push. The Action handles the deploy.
- **GitHub Codespaces**: a full VS Code in your browser. Free 60h/month per account. Edit, run `python3 generator/build.py` to preview locally, push.
- **github.com mobile editor**: tap a file → pencil icon → edit → commit. Fastest for one-line tweaks.

For chatting with Chalk on the go, install the Chalk persona skill in `claude.ai`:

1. On any device, go to `claude.ai` → Settings → Skills.
2. Upload `skills/persona/SKILL.md` from this repo.
3. The Chalk persona is now available in every conversation, including on the iOS Claude app.

## Adding a course

```text
> add a new course
```

Or copy `courses/mat-d/` as a template and edit `config.md`.

## License

MIT.
