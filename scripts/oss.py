"""Rewrite the README's open-source section from GitHub search.

    GITHUB_TOKEN=... python scripts/oss.py

Counts USER's merged public pull requests in other people's projects, opened on or
after SINCE, leaving out EXCLUDE_ORGS and projects under MIN_STARS. Only the text
between the OSS markers in README.md changes.
"""

from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

USER = "Kcodess2807"
SINCE = "2026-11-01"
EXCLUDE_ORGS = ["AIGravity"]  # work repositories, not open source
MIN_STARS = 100
MAX_ROWS = 5

README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- OSS:START -->", "<!-- OSS:END -->"


def api(path: str) -> dict:
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def query() -> str:
    excluded = " ".join(f"-org:{org}" for org in EXCLUDE_ORGS)
    return f"is:pr is:merged is:public author:{USER} -user:{USER} {excluded} created:>={SINCE}"


def search() -> list[dict]:
    items, page = [], 1
    while True:
        q = urllib.parse.urlencode({"q": query(), "sort": "created", "per_page": 100, "page": page})
        data = api(f"search/issues?{q}")
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"] or page == 10:
            return items
        page += 1


def title(text: str, limit: int = 90) -> str:
    tagless = re.sub(r"^\[[^\]]+\]:?\s*", "", text.strip())  # "[Bug] ", "[bug]: "
    short = re.sub(r"^[a-z]+(\([^)]*\))?!?:\s*", "", tagless)  # "fix(scope): "
    if short != tagless:  # conventional-commit subjects start lowercase
        short = short[:1].upper() + short[1:]
    if len(short) > limit:
        short = short[:limit].rsplit(" ", 1)[0] + "…"
    return short


def render() -> str:
    projects: dict[str, list[dict]] = {}
    for pr in search():  # newest first
        projects.setdefault(pr["repository_url"].split("repos/")[1], []).append(pr)
    known = {r: prs for r, prs in projects.items() if api(f"repos/{r}")["stargazers_count"] >= MIN_STARS}
    total = sum(map(len, known.values()))
    lines = [f"{total} merged pull requests in {len(known)} projects since {date.fromisoformat(SINCE):%B %Y}. "
             "The latest in each:", ""]
    for repo, prs in list(known.items())[:MAX_ROWS]:
        merged = f"https://github.com/{repo}/pulls?q=is%3Apr+is%3Amerged+author%3A{USER}"
        lines.append(f"- **[{repo}]({merged})** ({len(prs)}): [{title(prs[0]['title'])}]({prs[0]['html_url']})")
    return "\n".join(lines)


def main() -> None:
    text = README.read_text(encoding="utf-8")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{render()}\n{END}{tail}", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
