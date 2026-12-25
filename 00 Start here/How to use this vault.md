---
tags: [meta]
---

## Open it in Obsidian

1. Install Obsidian (free) from obsidian.md.
2. Unzip `Physics_Vault.zip`. You get a folder called `Physics Vault`.
3. In Obsidian: **Open folder as vault** → choose that folder.
4. Open [[index|the home page]] (the note called `index`; the website version needs that name). Right-click its tab → **Pin** so it stays open.

Nothing to install: math, callouts, images and links all work in plain Obsidian.

## How it is organised

| Folder | What is inside |
|:--|:--|
| `00 Start here` | this note, the sharing guide, how to contribute |
| `01 Roadmap` | the routine and the path ahead |
| `02 Electrodynamics from Zero` | the 13-chapter course, one note per chapter, with next/previous links |
| `03 Cheat sheets` | mechanics, Kepler, electricity, maths, probability and uncertainty |
| `04 Lessons` | subfolders `Physics`, `Maths`, `Probability and data`, `Solved problems` |
| `05 Muon g-2 research paper` | notes, the basics story, research sets |
| `06 Mock exams` | two mocks with marked solutions |
| `07 Projects` | one folder per experiment (note, `data/`, `code/`, `photos/`); `Explainers` for how-it-works notes |
| `PDFs` | the original LaTeX PDFs (print these) |
| `attachments` | all the drawings |
| `templates` | experiment, lesson, weekly-log and study-note templates (not published) |
| `private` | personal notes: my prompt, and `Study` with my review table and study notes; never uploaded to GitHub |

## Things that make it nicer

- **Folded solutions.** Solutions in the research sets are folded callouts: try the problem, then click the title to open the answer.
- **Graph view** (left sidebar): shows how the notes link together.
- **Backlinks** (right sidebar): every note that links to the one you are reading.
- **Search:** `Ctrl/Cmd + Shift + F`. Quick open: `Ctrl/Cmd + O`.
- **Tags** are in each note's properties; click one to list all notes with it. Type tags: `#lesson`, `#cheatsheet`, `#course`, `#practice`, `#solutions`, `#mock`, `#project`, `#roadmap`, `#index`, `#meta`. Topic tags: `#mechanics`, `#electrodynamics`, `#optics`, `#relativity`, `#quantum`, `#thermodynamics`, `#math`, `#probability`, `#g-2`, `#particle-physics`.
- **Reading view** (`Ctrl/Cmd + E`) shows the math typeset. In editing view it is typeset when the cursor is elsewhere.

## Adding your own notes

- New note: `Ctrl/Cmd + N`. Link with `[[`, Obsidian suggests note names.
- Math: `$E = mc^2$` inline, and `$$ ... $$` on their own lines for display.
- A callout:

```
> [!tip] Key idea
> Text here.
```

- Paste an image: it goes into `attachments` automatically (already set in Settings → Files and links).
- Templates: turn on Settings → Core plugins → **Templates** (the folder is already set to `templates`), then use the command "Insert template" in a new note.
- Study notes: one short *chapter note* per session and at most two *problem cards* a week, as in the part "Notes and review" of the [[Physics Roadmap v5|roadmap]]. Once a week, a *Weekly log*, e.g. `Log 2027-01-02`.
