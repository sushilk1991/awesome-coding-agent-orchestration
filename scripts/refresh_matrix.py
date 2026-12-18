#!/usr/bin/env python3
"""Refresh the Last commit column of the compatibility matrix in README.md.

Reads every table row between <!-- MATRIX:START --> and <!-- MATRIX:END -->,
takes the GitHub repo from the link in the Tool cell, and writes the date
(UTC, YYYY-MM-DD) of the latest commit on that repo's default branch into the
Last commit cell. Nothing outside the markers changes.

Usage:
  python3 scripts/refresh_matrix.py            # update README.md in place
  python3 scripts/refresh_matrix.py --check    # report changes, write nothing

Auth: uses GITHUB_TOKEN or GH_TOKEN if set, otherwise falls back to `gh api`.
Exit code is 0 on success. If a repo cannot be read, its old date stays.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

START = "<!-- MATRIX:START -->"
END = "<!-- MATRIX:END -->"
DATE_COL = "Last commit"
SLUG_RE = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?/?(?:[)#\s]|$)")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def join_row(cells):
    return "| " + " | ".join(cells) + " |"


def api_get(path):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req = urllib.request.Request(
            "https://api.github.com/" + path,
            headers={
                "Authorization": "Bearer " + token,
                "Accept": "application/vnd.github+json",
                "User-Agent": "refresh-matrix",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    if shutil.which("gh"):
        out = subprocess.run(["gh", "api", path], capture_output=True, text=True)
        if out.returncode:
            raise RuntimeError(out.stderr.strip())
        return json.loads(out.stdout)
    raise RuntimeError("no GITHUB_TOKEN and no gh CLI")


def last_commit_date(slug):
    commits = api_get(f"repos/{slug}/commits?per_page=1")
    if not commits:
        return None
    c = commits[0]["commit"]
    stamp = (c.get("committer") or c.get("author") or {}).get("date", "")
    return stamp[:10] if DATE_RE.match(stamp[:10]) else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--check", action="store_true", help="do not write the file")
    args = ap.parse_args()

    with open(args.readme, encoding="utf-8") as f:
        text = f.read()
    if text.count(START) != 1 or text.count(END) != 1:
        sys.exit(f"expected exactly one {START} and one {END} in {args.readme}")
    head, rest = text.split(START, 1)
    block, tail = rest.split(END, 1)

    lines = block.split("\n")
    date_idx = None
    changed = 0
    failed = 0
    rows = 0
    cache = {}
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        cells = split_row(line)
        if date_idx is None:
            if DATE_COL in cells:
                date_idx = cells.index(DATE_COL)
            continue
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        m = SLUG_RE.search(cells[0])
        if not m or date_idx >= len(cells):
            print(f"skip row without a GitHub link: {line.strip()}", file=sys.stderr)
            continue
        slug = m.group(1)
        rows += 1
        if slug not in cache:
            try:
                cache[slug] = last_commit_date(slug)
            except (urllib.error.URLError, RuntimeError, KeyError, ValueError) as e:
                print(f"could not read {slug}: {e}", file=sys.stderr)
                cache[slug] = None
        new = cache[slug]
        if new is None:
            failed += 1
            continue
        if cells[date_idx] != new:
            print(f"{slug}: {cells[date_idx]} -> {new}")
            cells[date_idx] = new
            lines[i] = join_row(cells)
            changed += 1

    if date_idx is None:
        sys.exit(f"no '{DATE_COL}' column found in the matrix")

    new_text = head + START + "\n".join(lines) + END + tail
    if changed and not args.check:
        with open(args.readme, "w", encoding="utf-8") as f:
            f.write(new_text)
    print(f"rows: {rows}, updated: {changed}, unreadable: {failed}"
          + (" (check only, nothing written)" if args.check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
