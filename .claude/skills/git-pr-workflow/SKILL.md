---
name: git-pr-workflow
description: >-
  The git/GitHub discipline for this repo — branch, commit, push, and (only when asked) open a PR.
  Use when the user says "commit", "push", "commit and push", "open/raise a PR", "push my changes",
  or when finishing a chunk of work. Encodes the hard-won gotchas: work on gen-ai-pranathi-dev, use
  the saved personal token (bypass VS Code's askpass), never stage .env/logs, and ALWAYS ask before
  opening a pull request.
---

# Git / PR workflow (this repo)

Repo: `banuri873/agentic-topic-mastery` (private). Default integration branch: `main`. Do feature
work on **`gen-ai-pranathi-dev`** and merge to `main` via PR — never commit straight to `main`.

## Golden rules
- **ALWAYS ask the user before opening a PR.** Committing + pushing the branch is fine; raising the
  PR is a separate step that needs an explicit go-ahead. (Standing user preference.)
- **Never stage secrets or noise:** `.env` and `*.log` are git-ignored — confirm they're not staged
  before every commit.

## Procedure

### 1. Branch
```bash
git rev-parse --abbrev-ref HEAD          # confirm you're on gen-ai-pranathi-dev
git checkout gen-ai-pranathi-dev         # or: git checkout -b <new-branch> for isolated work
```
Never commit directly to `main`.

### 2. Stage + safety check
```bash
git add <specific files>                 # prefer explicit paths over `git add -A`
git status --short
git diff --cached --name-only | grep -E '(^|/)\.env$|\.log$' && echo "STOP: secret/log staged" || echo "clean"
```

### 3. Commit (end the message with the trailer)
```
<summary line>

<body>

Co-Authored-By: Claude Opus 4.8 <noreply@anthropic.com>
```

### 4. Push — bypass VS Code's askpass
VS Code sets `GIT_ASKPASS` to its own helper, which authenticates as the user's **Nxtwave work**
GitHub account (no push access → misleading "Repository not found"). Force the saved personal token:
```bash
GIT_ASKPASS= git push -u origin gen-ai-pranathi-dev
```
The token lives in `~/.git-credentials` (`https://banuri873:<token>@github.com`). If it's missing or
expired, recreate it (classic token, `repo` scope, generated while signed in as **banuri873**):
```bash
read -rsp "Paste token: " TOK; echo
printf 'https://banuri873:%s@github.com\n' "$(printf %s "$TOK" | tr -d '[:space:]')" > ~/.git-credentials
chmod 600 ~/.git-credentials
```

### 5. Open a PR — ONLY after asking
After pushing, **ask the user "want me to open the PR?"** and wait. If yes, either:
- Give them the compare URL: `https://github.com/banuri873/agentic-topic-mastery/compare/main...gen-ai-pranathi-dev`, or
- Create it via the API with the saved token:
```bash
TOK=$(sed -nE 's#https://[^:]*:([^@]*)@github.com.*#\1#p' ~/.git-credentials | head -1)
curl -s -X POST -H "Authorization: token $TOK" -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/banuri873/agentic-topic-mastery/pulls \
  -d '{"title":"…","head":"gen-ai-pranathi-dev","base":"main","body":"…"}'
```
PR body ends with: `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.

## Verify
- `git status` clean after commit; `git log --oneline -1` shows your commit.
- `git remote -v` → `origin https://github.com/banuri873/agentic-topic-mastery.git`.
- The GitHub repo/branch shows your files **without** `.env` or `*.log`.

## Notes / gotchas
- "Repository not found" on a *private* repo almost always = wrong account/credentials (askpass), not
  a missing repo. Re-check step 4.
- Token errors: `redirect`/CR issues come from copying a token with a trailing newline — the
  `tr -d '[:space:]'` in step 4 strips it.
- `gh` CLI is not installed here; use the compare URL or the API.
