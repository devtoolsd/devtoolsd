#!/usr/bin/env python3
"""Check the website, docs_url, and GitHub repo of content files.

Usage:
    python3 scripts/check-links.py content/tools/git.md content/tools/docker.md
    python3 scripts/check-links.py --new          # every untracked content file
    python3 scripts/check-links.py --section tools

Flags links that are dead (4xx, 5xx, timeout), GitHub repos that have moved to a
new owner or name, and websites that now redirect to a different host. A 403 from
a site that is clearly alive usually means it blocks automated clients.
Requires PyYAML. Uses 3 workers and retries 5xx once to stay polite to GitHub.
"""
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
UA = "Mozilla/5.0 (compatible; devtools-directory-link-checker/1.0)"


def fetch(url, method="HEAD"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl()
    except urllib.error.HTTPError as e:
        if method == "HEAD" and e.code in (400, 403, 404, 405, 501):
            return fetch(url, "GET")
        return e.code, url
    except Exception as e:  # noqa: BLE001
        if method == "HEAD":
            return fetch(url, "GET")
        return f"ERR {type(e).__name__}", url


def check(job):
    f, kind, url = job
    status, final = fetch(url)
    for wait in (4, 10):
        bad = (isinstance(status, int) and status >= 500) or (isinstance(status, str) and status.startswith("ERR"))
        if bad:
            time.sleep(wait)
            status, final = fetch(url)
    return f, kind, url, status, final


def host(u):
    return re.sub(r"^https?://(www\.)?", "", u).split("/")[0]


def main(args):
    if args == ["--new"]:
        out = subprocess.run(["git", "status", "--porcelain", "-uall", "content"], cwd=ROOT,
                             capture_output=True, text=True).stdout
        files = [ROOT / l[3:] for l in out.splitlines() if l.startswith("??") and l.endswith(".md")]
    elif args[:1] == ["--section"]:
        files = sorted((ROOT / "content" / args[1]).glob("*.md"))
    else:
        files = [Path(a) if Path(a).is_absolute() else ROOT / a for a in args]
    jobs = []
    for f in files:
        if f.name == "_index.md":
            continue
        m = re.match(r"^---\n(.*?)\n---", f.read_text(), re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        if fm.get("website"):
            jobs.append((f.name, "website", fm["website"]))
        if fm.get("docs_url") and fm["docs_url"] != fm.get("website"):
            jobs.append((f.name, "docs", fm["docs_url"]))
        if fm.get("github"):
            jobs.append((f.name, "github", f"https://github.com/{fm['github']}"))
    flagged = 0
    with ThreadPoolExecutor(max_workers=3) as ex:
        for f, kind, url, status, final in ex.map(check, jobs):
            note = None
            if not (isinstance(status, int) and 200 <= status < 400):
                note = f"DEAD {status}"
            elif kind == "github" and final.rstrip("/").lower() != url.rstrip("/").lower():
                note = f"MOVED -> {final}"
            elif kind == "website" and host(url) != host(final):
                note = f"HOST -> {final}"
            if note:
                flagged += 1
                print(f"{f:34} {kind:8} {url}  {note}")
    print(f"checked {len(jobs)} urls in {len(files)} files, {flagged} flagged")


if __name__ == "__main__":
    main(sys.argv[1:])
