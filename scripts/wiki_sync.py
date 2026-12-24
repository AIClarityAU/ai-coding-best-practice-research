#!/usr/bin/env python3
"""Build the GitHub Wiki tab pages from the public wiki's markdown on main.

Stdlib only. Usage:
    python3 scripts/wiki_sync.py --out DIR      write pages into DIR
    python3 scripts/wiki_sync.py --check        exit 1 on a broken link or name collision
    (both flags may be combined; --root DIR overrides the repo root)

Published (include rule): root *.md files, and *.md under topics/, findings/,
experiments/. Everything else is excluded: .github/, scripts/, tests/, briefs/,
log/, docs/, reviews/, ontology/, skills/, feed/, sources/, and any hidden or
cache folder (.private-cache etc.). A link from a published page to an excluded
or non-markdown file points at that file on main.

Page names are flat and deterministic: the path without ".md" with "/" replaced
by "-" (findings/F-0001-x.md -> findings-F-0001-x). README.md becomes Home.
Two files mapping to one name, or to a reserved name, are a collision.

Metadata stays collapsed: a leading <details> block is kept as is, and a raw
leading YAML frontmatter block is converted into one.
"""
import argparse
import posixpath
import re
import sys
from pathlib import Path

REPO = "AIClarityAU/ai-coding-best-practice-research"  # pii-ok: test fixture id or public repo slug, not a secret
BLOB = f"https://github.com/{REPO}/blob/main/"
TREE = f"https://github.com/{REPO}/tree/main/"
PUBLISHED_DIRS = ("topics", "findings", "experiments")
RESERVED = {"Home", "_Sidebar", "_Footer"}
SECTIONS = (("topics", "Topics"), ("findings", "Findings"), ("experiments", "Experiments"))
LINK_RE = re.compile(r"(?<!\!)(\[(?:[^\]\\]|\\.)*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def is_published(rel):
    """rel: posix path relative to repo root."""
    if not rel.endswith(".md"):
        return False
    parts = rel.split("/")
    if any(p.startswith(".") for p in parts):
        return False
    if len(parts) == 1:
        return True
    return parts[0] in PUBLISHED_DIRS


def page_name(rel):
    if rel == "README.md":
        return "Home"
    return rel[:-3].replace("/", "-")


def list_files(root):
    out = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if any(part.startswith(".") or part == "__pycache__" for part in rel.split("/")):
            continue
        out.append((rel, p.is_dir()))
    return out


def collapse_frontmatter(text):
    """Convert a raw leading YAML frontmatter block into a collapsed <details>."""
    m = re.match(r"---\n(.*?\n)---\n+", text, re.S)
    if not m:
        return text
    return ("<details><summary>Metadata</summary>\n\n```yaml\n" + m.group(1).rstrip("\n")
            + "\n```\n\n</details>\n\n" + text[m.end():])


def rewrite_links(text, rel, names, exists, errors):
    """Rewrite relative links in text of file rel. names: rel->page; exists: rel->is_dir."""
    base = posixpath.dirname(rel)
    out, in_fence = [], False

    def sub(m):
        target = m.group(2)
        if re.match(r"^([a-zA-Z][a-zA-Z0-9+.-]*:|#|//)", target):
            return m.group(0)
        path, _, frag = target.partition("#")
        frag = "#" + frag if frag else ""
        if not path:
            return m.group(0)
        res = posixpath.normpath(posixpath.join(base, path))
        if res.startswith("..") or res not in exists:
            errors.append(f"{rel}: broken link {target}")
            return m.group(0)
        if res in names:
            return f"{m.group(1)}{names[res]}{frag}{m.group(3)}"
        url = (TREE if exists[res] else BLOB) + res
        return f"{m.group(1)}{url}{frag}{m.group(3)}"

    for line in text.split("\n"):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
        elif in_fence:
            out.append(line)
        else:
            out.append(LINK_RE.sub(sub, line))
    return "\n".join(out)


def title_of(text, fallback):
    for line in text.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def build(root):
    """Return (pages dict name.md -> text, errors list)."""
    root = Path(root)
    files = list_files(root)
    exists = {rel: isdir for rel, isdir in files}
    published = [rel for rel, isdir in files if not isdir and is_published(rel)]
    errors, names, seen = [], {}, {}
    for rel in published:
        n = page_name(rel)
        if n in RESERVED and rel != "README.md":
            errors.append(f"{rel}: page name {n} is reserved")
        if n in seen:
            errors.append(f"collision: {rel} and {seen[n]} both map to {n}")
        seen[n] = rel
        names[rel] = n
    pages, titles = {}, {}
    for rel in published:
        text = (root / rel).read_text(encoding="utf-8")
        text = collapse_frontmatter(text)
        text = rewrite_links(text, rel, names, exists, errors)
        pages[names[rel] + ".md"] = text
        titles[rel] = title_of(text, names[rel])
    side = ["**[Home](Home)**", ""]
    top = [r for r in published if "/" not in r and r != "README.md"]
    if top:
        side += ["### Reference", ""] + [f"- [{titles[r]}]({names[r]})" for r in top] + [""]
    for d, label in SECTIONS:
        rels = [r for r in published if r.startswith(d + "/")]
        if rels:
            side += [f"### {label}", ""] + [f"- [{titles[r]}]({names[r]})" for r in rels] + [""]
    pages["_Sidebar.md"] = "\n".join(side).rstrip("\n") + "\n"
    pages["_Footer.md"] = (
        "This Wiki tab is generated from the `main` branch of "
        f"[{REPO}](https://github.com/{REPO}) on every merge. "
        "Edits made in the Wiki tab are overwritten; propose changes in the repository.\n")
    return pages, errors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    pages, errors = build(a.root)
    for e in errors:
        print("ERROR:", e, file=sys.stderr)
    if a.out and not errors:
        out = Path(a.out)
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.md"):
            old.unlink()
        for name, text in pages.items():
            (out / name).write_text(text, encoding="utf-8")
    print(f"{len(pages)} pages, {len(errors)} errors")
    return 1 if errors and (a.check or a.out) else 0


if __name__ == "__main__":
    sys.exit(main())
