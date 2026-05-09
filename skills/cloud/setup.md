# chalk:cloud — one-time setup

Five minutes on a desktop. After this, you can author chalk content from the iOS Claude app without ever opening Working Copy or a git client.

## 1. Generate a fine-grained PAT

Go to https://github.com/settings/personal-access-tokens/new.

| Field | Value |
|---|---|
| Token name | `chalk-cloud` |
| Expiration | 90 days (or whatever you're comfortable rotating) |
| Repository access | **Only select repositories** → `caputventi/chalk` |
| Repository permissions → Contents | **Read and write** |
| Repository permissions → Metadata | **Read-only** (this is auto-selected) |

Leave every other permission untouched. Click **Generate token**, copy the value (`ghp_...`). It's shown once.

## 2. Stash it in a Project on claude.ai

claude.ai has Projects (web sidebar → New Project). The skill reads the token from your Project Instructions.

1. Create a Project named `Chalk` (or rename an existing one).
2. Open Project settings → **Custom Instructions**.
3. Paste exactly this single line, with your real token in place of the placeholder:
   ```
   CHALK_GITHUB_TOKEN=ghp_paste_your_real_token_here
   ```
4. Save.

You can add normal natural-language instructions to the Project on top of that line. The skill only looks for the literal `CHALK_GITHUB_TOKEN=...` pattern.

## 3. Upload the skill

1. On claude.ai (web), go to Settings → **Skills** (also called Features → Skills depending on the surface).
2. Zip the `skills/cloud/` folder from the chalk repo:
   ```bash
   cd /path/to/chalk/skills
   zip -r chalk-cloud.zip cloud/
   ```
3. Click **Upload skill**, select `chalk-cloud.zip`.
4. Repeat for `chalk:persona` if you haven't already (`zip -r chalk-persona.zip persona/`).

Skills are per-account, not org-wide — anyone else on your team needs to repeat steps 2–3 with their own PAT in their own Project.

## 4. Verify

In a new conversation inside the **Chalk** project:

> Visa panel-status

If everything is wired, you get back the latest commit SHA and the panel URL. If you get `no_token`, recheck step 2 — the token line has to be exactly `CHALK_GITHUB_TOKEN=ghp_...`, no quotes, no extra spaces.

## Rotation

When the PAT is about to expire, generate a new one (step 1) and overwrite the line in Project Instructions. No re-upload of the skill needed.

## Revocation

If the token leaks, revoke it immediately at https://github.com/settings/personal-access-tokens. Then generate a new one and update Project Instructions.

## Why fine-grained, not classic

A classic PAT scopes to your whole GitHub account. A fine-grained token scoped to one repo with `Contents: read+write` and nothing else can only do what the skill needs. If it leaks, the blast radius is bounded.
