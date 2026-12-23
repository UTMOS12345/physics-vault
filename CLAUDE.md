---
draft: true
tags: [meta]
---

# Instructions for Claude Code in this vault

This folder is my Obsidian physics vault and also a public GitHub repository that builds a website with Quartz (GitHub Actions → GitHub Pages). I am a high-school student and new to git: explain each step in one plain sentence, and ask before anything that cannot be undone.

## Rules (always)

- **Never** commit or push anything in `private/` (it is in `.gitignore`; keep it there). Never print, store or commit tokens or passwords.
- Never force-push, rewrite history, delete notes, or rename notes without asking me first. If a note is renamed, update every `[[link]]` to it.
- Don't change the physics content of a note unless I ask. Fix only format problems the checker reports, and tell me what you changed.
- Ask before installing any software.
- Before every commit: run the checker, show me a short summary of what changed (`git status`), then commit with a clear message ("Add oscillations lesson", "Fix sign in induction lesson").
- Personal details stay out of public files: no full name unless I say so, no address, school, phone, or email. Photos (`.jpg`) must have GPS data removed before committing.

## The checker

```
python .github/scripts/check_vault.py
```

Errors must be fixed before pushing (broken links, broken math, placeholders, public notes linking to `private/`). Warnings are fine but tell me about them.

## Note format (for any note you write or edit)

- YAML frontmatter with tags, e.g. `tags: [lesson, optics]`. No H1 (the file name is the title); sections are `##`.
- Links `[[Exact note name]]` or `[[Exact note name|text]]`; inside tables write `[[Note\|text]]`. Images `![[name.png]]`, files in `attachments/`.
- Callouts: `[!info]` key idea, `[!tip] What to draw`, `[!example] Worked problem N: title`, `[!warning] Traps`, `[!question] Practice`, `[!success]-` folded solution. Every line inside a callout starts with `> `.
- Math must work in Obsidian (MathJax) and on the website (KaTeX): `$...$` inline; `$$` alone on its own line before and after display math; multi-line display math inside `\begin{gathered}` or `\begin{aligned}`; no `\newcommand`; units as `9.81\,\mathrm{m/s^2}`; no `|` inside math in tables (use `\vert`); a literal dollar is `\$`; real dashes (–), not `--`.
- New notes go in the matching numbered folder. If a note should appear on the home page, add a line to `index.md`.
- Templates for new notes are in `templates/` (experiment, lesson, weekly log).
- Experiments: one folder per experiment in `07 Projects/<name>/` with the note, `data/` (raw CSV, never edited by hand), `code/` (scripts) and `photos/`.

## Publishing changes (when I say "publish my changes")

1. `git pull` (in case I edited on GitHub).
2. Run the checker; fix errors or ask me.
3. Show me what changed, commit with a clear message, `git push`.
4. Watch the "Deploy Quartz site to GitHub Pages" run (`gh run list --limit 1`, `gh run watch <id> --exit-status`). If it fails, read `gh run view <id> --log-failed`, explain the problem simply, fix it, and push again.
5. Tell me the site link when it is live.

## First-time setup (only once)

Do these in order, explaining each step:

1. **Tools.** Check `git --version` and `gh --version`. If one is missing, ask me, then install it (Windows: `winget install --id Git.Git` / `winget install --id GitHub.cli`; macOS: `brew install git gh`).
2. **Login.** Run `gh auth status`; if I am not logged in, run `gh auth login` (GitHub.com, HTTPS, log in with a web browser) and wait for me to finish in the browser.
3. **Ask me** three things: my GitHub username (check it with `gh api user --jq .login`), the repository name (suggest `physics-vault`), and the name to credit in the license (suggest my first name or username).
4. **Placeholders.** Replace `YOUR-GITHUB-USERNAME`, `YOUR-REPO` and `YOUR NAME` in `README.md`, `index.md`, `LICENSE`, `LICENSE-CODE` and `CITATION.cff`. Then run the checker until it reports 0 errors.
5. **Privacy check.** Confirm `private/` is in `.gitignore`. Search the public notes for emails, phone numbers and anything personal, and show me what you find before going on.
6. **Git.** `git init -b main`. Set `user.name` to my username and `user.email` to my private GitHub address, `<id>+<username>@users.noreply.github.com` (id from `gh api user --jq .id`), for this repository only. Tell me to also tick "Keep my email addresses private" in GitHub → Settings → Emails. Then `git add -A`, show me `git status` (check `private/` is NOT listed), and commit "First version of the Physics Vault".
7. **Create the repository and push:** `gh repo create <repo> --public --source=. --remote=origin --push --description "Physics notes, lessons and experiments, derived from zero"`.
8. **Turn on the website:** `gh api --method POST repos/<user>/<repo>/pages -f build_type=workflow` (if Pages already exists, use `--method PUT`). Then `gh workflow run deploy.yml`, find the run with `gh run list --workflow deploy.yml --limit 1`, and watch it with `gh run watch <id> --exit-status`. Fix any failure as in "Publishing changes".
9. **Repository extras:** `gh repo edit <user>/<repo> --homepage https://<user>.github.io/<repo>/ --enable-discussions --add-topic physics --add-topic obsidian --add-topic quartz --add-topic open-education`, and `gh label create mistake --color D93F0B --description "Wrong formula, number or explanation"`.
10. **Check the site** opens at `https://<user>.github.io/<repo>/` (the first deploy can take a few minutes) and give me the link.
11. **Explain the routine:** how to update with GitHub Desktop, with the Obsidian "Git" plugin, or by asking you "publish my changes"; and how to get a DOI later (zenodo.org → log in with GitHub → switch on the repository → create a GitHub Release).
