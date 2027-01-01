"""Counts my public commits by hour of day and redraws assets/hours-*.svg.

Lists public, non-fork repos through the GitHub API, clones each one without
file contents, and reads author timestamps from `git log`. Nothing but the
final 24 counts is kept. Pass a folder of existing clones to skip the network.

    GITHUB_TOKEN=... python scripts/hours.py
    python scripts/hours.py path/to/clones
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request

import draw

USER = "raiashpanda007"
NAMES = {"Ashwin", "Ashwin Rai"}  # the names I commit under
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def repos():
    page, found = 1, []
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", f"Bearer {os.environ['GITHUB_TOKEN']}")
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)
        found += [x["clone_url"] for x in batch if not x["fork"] and x["size"]]
        if len(batch) < 100:
            return found
        page += 1


def count(folders):
    seen, counts = set(), [0] * 24
    for folder in folders:
        log = subprocess.run(["git", "-C", str(folder), "log", "--no-merges", "--format=%H%x09%an%x09%at"],
                             capture_output=True, text=True, errors="replace").stdout
        for line in log.splitlines():
            sha, name, ts = line.split("\t")
            if name in NAMES and sha not in seen:
                seen.add(sha)
                counts[dt.datetime.fromtimestamp(int(ts), IST).hour] += 1
    return counts


def main():
    if len(sys.argv) > 1:
        counts = count(sorted(p for p in pathlib.Path(sys.argv[1]).iterdir() if p.is_dir()))
    else:
        with tempfile.TemporaryDirectory() as tmp:
            folders = []
            for i, url in enumerate(repos()):
                target = pathlib.Path(tmp) / str(i)
                # a failed clone should fail the run, not quietly shrink the chart
                subprocess.run(["git", "clone", "-q", "--bare", "--filter=tree:0", url, str(target)], check=True)
                folders.append(target)
            counts = count(folders)
    if not sum(counts):
        sys.exit("no commits found, leaving the existing chart alone")
    draw.variants("hours", draw.hours, counts)
    print(sum(counts), counts)


if __name__ == "__main__":
    main()
