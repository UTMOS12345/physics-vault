---
tags: [meta]
---

Three ways to share the vault, from easiest to best. The vault is already set up as an open-source project: `README.md`, `LICENSE` (CC BY 4.0 for notes, MIT for code), `CITATION.cff`, an issue template for reported mistakes, and a checker script (`.github/scripts/check_vault.py`).

> [!tip] Fastest way: let Claude Code do it
> Open Claude Code in this folder and paste the setup prompt (saved in `CLAUDE.md`, section "First-time setup"). It fills in your name, creates the GitHub repository, turns on the website and checks that it works. For later updates just say: **"publish my changes"**.

## Option 1: send the folder (2 minutes)

Zip the vault folder and send it (Telegram, Google Drive). Anyone with Obsidian opens it with **Open folder as vault**. Or send single PDFs from the `PDFs` folder to people who don't use Obsidian.

## Option 2: a free website with Quartz + GitHub Pages (about 20 minutes, recommended)

Quartz turns an Obsidian vault into a website with search, a graph, link previews, math and callouts. GitHub hosts it for free at `https://<your-username>.github.io/<repo-name>/`. The vault is already prepared: `index.md` is the home page, and the workflow file is already inside the hidden `.github` folder.

**Steps (nothing to install except GitHub Desktop):**

1. Make a free account on github.com.
2. Install **GitHub Desktop**. File → **Add local repository** → choose the vault folder → it offers to "create a repository" here: do it. Name it, e.g. `physics-notes`.
3. Click **Publish repository**. **Untick** "Keep this code private" (GitHub Pages is free only for public repositories).
4. On github.com, open the repository → **Settings** → **Pages** → under **Source** choose **GitHub Actions**.
5. Go to the **Actions** tab. The "Deploy Quartz site to GitHub Pages" run starts (if not, click it → **Run workflow**). After 1–3 minutes it shows the site address.
6. From now on: edit notes in Obsidian → in GitHub Desktop write a short message → **Commit** → **Push**. The site updates by itself.

**Updating from inside Obsidian:** install the community plugin **Git** (by Vinzent). Then one command (or an automatic timer) commits and pushes your changes without leaving Obsidian.

> [!warning] Before you publish
> - Everything in the repository becomes public, including its whole history.
> - The `private` folder is listed in `.gitignore`, so it **never leaves your computer**. Personal notes go there (your "About me" prompt is already there).
> - Before the first upload, replace the placeholders `YOUR NAME`, `YOUR-GITHUB-USERNAME` and `YOUR-REPO` in `README.md`, `index.md`, `LICENSE`, `LICENSE-CODE` and `CITATION.cff`. Use a username or first name, not your full name, if you prefer.
> - If `.github` is missing (some unzip tools hide dot-folders), create it on github.com: **Add file → Create new file**, name it `.github/workflows/deploy.yml`, and paste the workflow below.

The workflow (from the Quartz documentation, already in the vault):

```yaml
name: Deploy Quartz site to GitHub Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: quartz-community/action@v1
        with:
          directory: .

  deploy:
    needs: build
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - id: deployment
        uses: actions/deploy-pages@v5
```

If your branch is called `master` instead of `main`, change `main` in the workflow. The site title is set in `quartz.config.yaml` (also in the vault):

```yaml
extends: default
configuration:
  pageTitle: Physics Vault
```

**Prefer the command line?** Clone Quartz itself (`git clone https://github.com/jackyzha0/quartz.git`, needs Node.js 22.22+), run `npm i` and `npx quartz create`, pick the `obsidian` template and **copy** this vault in, preview with `npx quartz build --serve` at `localhost:8080`, then push with `npx quartz sync`. Full guide: quartz.jzhao.xyz.

## Option 3: Obsidian Publish (paid, easiest to update)

Built into Obsidian: Settings → Core plugins → **Publish**, pick the notes, click publish. It costs \$8 per month billed yearly (\$10 month-to-month), with a 40% discount for students. Looks exactly like Obsidian, no setup at all.

## Get a DOI (permanent citation) with Zenodo

When a project is finished: log in to zenodo.org with GitHub, switch on your repository in Zenodo's GitHub settings, then on GitHub create a **Release** (e.g. `v1.0`). Zenodo archives that version forever and gives it a DOI you can put in a CV or an application.

## Which to choose

| | Cost | Setup | Updates |
|:--|:--|:--|:--|
| Zip / PDFs | free | none | send again |
| Quartz + GitHub Pages | free | ~20 min once | commit + push |
| Obsidian Publish | \$8–10 / month | 2 min | one click |

Also worth doing once the site is up: put the link in your CV and olympiad/university applications. A public set of derivations, projects and write-ups shows what you can do better than a certificate.
