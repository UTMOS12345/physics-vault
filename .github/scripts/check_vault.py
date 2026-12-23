#!/usr/bin/env python3
"""Check the Physics Vault before publishing.

Run from the vault folder:  python .github/scripts/check_vault.py
Exit code 0 = no errors (warnings are allowed), 1 = errors found.

Checks:
  errors   - [[links]] and ![[embeds]] that point to no file
           - unbalanced $ or $$ (math that would break)
           - a bare \\ inside $$...$$ without an environment (breaks KaTeX/MathJax)
           - '|' inside $...$ in a table row (breaks the table)
           - public notes that link to notes in private/
           - placeholders (YOUR-GITHUB-USERNAME, YOUR-REPO, YOUR NAME) left in files
  warnings - '--' used as a dash in text, raw HTML tags, files over 5 MB,
             JPG photos that may contain GPS location data
"""
import os
import re
import sys

ROOT = os.getcwd()
SKIP_DIRS = {".git", ".obsidian", ".trash", "node_modules", "templates", ".github"}
PLACEHOLDERS = ["YOUR-GITHUB-USERNAME", "YOUR-REPO", "YOUR NAME"]
# these files talk ABOUT the placeholders, so they are allowed to contain them
PLACEHOLDER_DOCS = {"CLAUDE.md", "00 Start here/Share it as a website.md"}

errors, warnings = [], []


def rel(p):
    return os.path.relpath(p, ROOT)


# collect all files
all_files, md_files = [], []
for d, dirs, fs in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
    for f in fs:
        p = os.path.join(d, f)
        all_files.append(p)
        if f.endswith(".md"):
            md_files.append(p)

names = set()
private_names = set()
for p in all_files:
    b = os.path.basename(p)
    stem = b[:-3] if b.endswith(".md") else b
    names.update({b, stem})
    r = rel(p).replace("\\", "/")
    names.update({r, r[:-3] if r.endswith(".md") else r})
    if r.startswith("private/"):
        private_names.update({b, stem})

link_re = re.compile(r"!?\[\[([^\]|#^]*)(?:[#^][^\]|]*)?(?:\\?\|[^\]]*)?\]\]")
inline_math = re.compile(r"\$[^$\n]+?\$")

for p in md_files:
    r = rel(p).replace("\\", "/")
    is_private = r.startswith("private/")
    text = open(p, encoding="utf-8").read()
    lines = text.split("\n")
    in_code = False
    in_math = False
    math_start = 0
    math_body = []
    for n, line in enumerate(lines, 1):
        core = re.sub(r"^(> ?)+", "", line)
        if core.lstrip().startswith("```") or core.lstrip().startswith("~~~"):
            in_code = not in_code
            continue
        if in_code:
            continue
        # strip inline code
        core_nc = re.sub(r"`[^`]*`", "", core)
        if core_nc.strip() == "$$":
            if not in_math:
                in_math, math_start, math_body = True, n, []
            else:
                in_math = False
                body = "\n".join(math_body)
                if "\\\\" in body and "\\begin{" not in body:
                    errors.append(f"{r}:{math_start}: display math has \\\\ but no environment; wrap it in \\begin{{gathered}}...\\end{{gathered}}")
            continue
        if in_math:
            math_body.append(core_nc)
            continue
        # links
        for m in link_re.finditer(core_nc):
            target = m.group(1).strip()
            if target == "":
                continue  # [[#heading]] link inside the same note
            if target not in names:
                errors.append(f"{r}:{n}: broken link [[{target}]]")
            elif target in private_names and not is_private:
                errors.append(f"{r}:{n}: public note links to private note [[{target}]]")
        # dollars
        s = core_nc.replace("\\$", "")
        if s.count("$$") % 2 == 1 and s.strip() != "$$":
            errors.append(f"{r}:{n}: unbalanced $$ on one line")
        s1 = s.replace("$$", "")
        if s1.count("$") % 2 == 1:
            errors.append(f"{r}:{n}: unbalanced $ (inline math not closed)")
        # pipes in math inside tables
        if core_nc.lstrip().startswith("|"):
            for m in inline_math.finditer(s1):
                if "|" in m.group(0):
                    errors.append(f"{r}:{n}: '|' inside math in a table row; use \\vert")
        # dashes and html (outside math)
        plain = inline_math.sub("", s1)
        if re.search(r"[^\s|:>-]--[^\s|:>-]", plain):
            warnings.append(f"{r}:{n}: '--' in text; use a real dash (–)")
        if re.search(r"<(div|span|br|p|img|table)\b", plain):
            warnings.append(f"{r}:{n}: raw HTML tag")
    if in_math:
        errors.append(f"{r}:{math_start}: $$ block never closed")
    if in_code:
        warnings.append(f"{r}: code block never closed")

# placeholders and big files
for p in all_files:
    r = rel(p).replace("\\", "/")
    if r.startswith("private/"):
        continue
    if os.path.getsize(p) > 5 * 1024 * 1024:
        warnings.append(f"{r}: larger than 5 MB")
    if r not in PLACEHOLDER_DOCS and (p.endswith((".md", ".cff", ".yml", ".yaml")) or os.path.basename(p).startswith("LICENSE")):
        t = open(p, encoding="utf-8", errors="ignore").read()
        for ph in PLACEHOLDERS:
            if ph in t:
                errors.append(f"{r}: placeholder '{ph}' not replaced")
    if p.lower().endswith((".jpg", ".jpeg", ".heic")):
        with open(p, "rb") as fh:
            head = fh.read(65536)
        if b"GPS" in head:
            warnings.append(f"{r}: photo may contain GPS location; strip it (e.g. exiftool -gps:all= FILE)")

for e in errors:
    print("ERROR  ", e)
for w in warnings:
    print("warning", w)
print(f"\n{len(md_files)} notes checked: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
