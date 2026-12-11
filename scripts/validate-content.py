#!/usr/bin/env python3
"""Validate devtools.directory content.

Usage:
    python3 scripts/validate-content.py            # errors fail the run (exit 1)
    python3 scripts/validate-content.py --strict   # warnings fail it too

Requires PyYAML (pip install pyyaml).

Checks, per content file:
  - frontmatter parses, `slug` equals the filename
  - `rank` is an integer from 1 to 100
  - name / description / website are present where the type needs them
  - body has at least two prose paragraphs (warning)
  - no em or en dashes in the body (warning)
  - cross references resolve: language, frameworks, related_*, stack tools, path steps
"""
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SECTIONS = ["tools", "languages", "frameworks", "libraries", "newsletters",
            "books", "courses", "resources", "paths"]
NEEDS_WEBSITE = {"tools", "languages", "frameworks", "libraries", "newsletters",
                 "books", "courses", "resources"}
TOOL_TYPES = {"editor", "ai", "cli", "devops", "cloud", "database", "testing", "api",
              "monitoring", "security", "build", "runtime", "messaging", "platform",
              "design", "productivity", "framework", "library", "other"}
PRICING = {"free", "freemium", "paid"}
GITHUB_RE = re.compile(r"^[\w.-]+/[\w.-]+$")

errors, warnings = [], []


def err(f, msg):
    errors.append(f"{f}: {msg}")


def warn(f, msg):
    warnings.append(f"{f}: {msg}")


def load(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return None, ""
    try:
        return yaml.safe_load(m.group(1)) or {}, m.group(2)
    except yaml.YAMLError as e:
        return {"__error__": str(e)}, ""


def prose_paragraphs(body):
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    paras = [p.strip() for p in re.split(r"\n\s*\n", body)]
    return [p for p in paras if p and not p.startswith(("#", "|", "-", "*", ">", "<"))
            and len(p.split()) >= 12]


def main():
    strict = "--strict" in sys.argv
    data = {s: {} for s in SECTIONS}
    bodies = {}
    for s in SECTIONS:
        for f in sorted((CONTENT / s).glob("*.md")):
            if f.name == "_index.md":
                continue
            fm, body = load(f)
            rel = f"content/{s}/{f.name}"
            if fm is None:
                err(rel, "no frontmatter")
                continue
            if "__error__" in fm:
                err(rel, f"YAML error: {fm['__error__']}")
                continue
            data[s][f.stem] = fm
            bodies[rel] = (s, fm, body)

    stacks = {}
    for f in sorted((ROOT / "data" / "stacks").glob("*.yaml")):
        stacks[f.stem] = yaml.safe_load(f.read_text(encoding="utf-8")) or {}

    slugs = lambda s: set(data[s])  # noqa: E731

    for rel, (s, fm, body) in bodies.items():
        stem = Path(rel).stem
        if fm.get("slug") != stem:
            err(rel, f"slug {fm.get('slug')!r} does not match filename")
        rank = fm.get("rank")
        if not isinstance(rank, int) or isinstance(rank, bool) or not 1 <= rank <= 100:
            err(rel, f"rank must be an integer 1-100 (got {rank!r})")
        for key in ("name", "description"):
            if not fm.get(key):
                err(rel, f"missing {key}")
        if s in NEEDS_WEBSITE and not str(fm.get("website", "")).startswith("http"):
            err(rel, "missing or invalid website")
        if fm.get("github") and not GITHUB_RE.match(str(fm["github"])):
            err(rel, f"github should be owner/repo (got {fm['github']!r})")
        if fm.get("pricing") and fm["pricing"] not in PRICING:
            err(rel, f"pricing {fm['pricing']!r} not in {sorted(PRICING)}")
        if s == "tools":
            if fm.get("tool_type") not in TOOL_TYPES:
                err(rel, f"tool_type {fm.get('tool_type')!r} not allowed")
            if not fm.get("categories"):
                warn(rel, "no categories")
        if s in ("frameworks", "libraries") and fm.get("language") not in slugs("languages"):
            err(rel, f"language {fm.get('language')!r} has no page")
        if s == "tools" and fm.get("language") and fm["language"] not in slugs("languages"):
            err(rel, f"language {fm['language']!r} has no page")
        for fw in fm.get("frameworks") or []:
            if fw not in slugs("frameworks"):
                warn(rel, f"framework {fw!r} has no page")
        for fw in fm.get("related_frameworks") or []:
            if fw not in slugs("frameworks"):
                warn(rel, f"related framework {fw!r} has no page")
        for lib in fm.get("related_libraries") or []:
            if lib not in slugs("libraries"):
                warn(rel, f"related library {lib!r} has no page")
        if s == "paths":
            for step in fm.get("steps") or []:
                target = {"tool": "tools", "framework": "frameworks", "course": "courses",
                          "book": "books", "resource": "resources", "language": "languages",
                          "library": "libraries"}.get(step.get("type"))
                if target is None or step.get("slug") not in slugs(target):
                    err(rel, f"path step {step.get('type')}:{step.get('slug')} does not resolve")

        paras = prose_paragraphs(body)
        if len(paras) < 2:
            warn(rel, f"body has {len(paras)} prose paragraph(s), want 2 or more")
        if re.search(r"[–—]", body):
            warn(rel, "em/en dash in body")

    for name, st in stacks.items():
        rel = f"data/stacks/{name}.yaml"
        rank = st.get("rank")
        if not isinstance(rank, int) or not 1 <= rank <= 100:
            err(rel, f"rank must be an integer 1-100 (got {rank!r})")
        for t in st.get("tools") or []:
            if t not in slugs("tools"):
                warn(rel, f"tool {t!r} has no page")
        for fw in st.get("frameworks") or []:
            if fw not in slugs("frameworks"):
                warn(rel, f"framework {fw!r} has no page")
        if st.get("language") and st["language"] not in slugs("languages"):
            warn(rel, f"language {st['language']!r} has no page")
        for rs in st.get("related_stacks") or []:
            if rs not in stacks:
                warn(rel, f"related stack {rs!r} does not exist")

    counts = Counter({s: len(v) for s, v in data.items()})
    counts["stacks"] = len(stacks)
    print("items:", dict(counts), "total", sum(counts.values()))
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors or (strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
