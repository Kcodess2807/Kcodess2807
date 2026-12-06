"""Rewrite the README's open-source section from GitHub search.

    GITHUB_TOKEN=... python scripts/oss.py

Lists public pull requests and issues by USER in repositories USER does not own,
created on or after SINCE, leaving out EXCLUDE_ORGS. Only the text between the
OSS markers in README.md changes.
"""

from __future__ import annotations

import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

USER = "Kcodess2807"
SINCE = "2026-11-01"
EXCLUDE_ORGS = ["AIGravity"]  # work repositories, not open source
MAX_ROWS = 10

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


def query(kind: str) -> str:
    excluded = " ".join(f"-org:{org}" for org in EXCLUDE_ORGS)
    return f"is:{kind} is:public author:{USER} -user:{USER} {excluded} created:>={SINCE}"


def search(kind: str) -> list[dict]:
    items, page = [], 1
    while True:
        q = urllib.parse.urlencode({"q": query(kind), "sort": "created", "per_page": 100, "page": page})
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
    return short.replace("|", "\\|")


def stars(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def search_link(kind: str, total: int, noun: str) -> str:
    if total <= MAX_ROWS:
        return ""
    params = {"q": query(kind), "type": "pullrequests" if kind == "pr" else "issues"}
    return f"[All {total} {noun} →](https://github.com/search?{urllib.parse.urlencode(params)})"


def render() -> str:
    prs = [p for p in search("pr") if p["pull_request"]["merged_at"] or p["state"] == "open"]
    issues = search("issue")
    repos = {i["repository_url"].split("repos/")[1] for i in prs + issues}
    star_count = {r: api(f"repos/{r}")["stargazers_count"] for r in repos}

    def row(item: dict, status: str) -> str:
        repo = item["repository_url"].split("repos/")[1]
        project = f"[{repo}](https://github.com/{repo}) · ★ {stars(star_count[repo])}"
        return f"| {project} | [{title(item['title'])}]({item['html_url']}) | {status} |"

    merged = sum(1 for p in prs if p["pull_request"]["merged_at"])
    top = sorted(repos, key=star_count.get, reverse=True)[:3]
    lines = [
        f"**{merged} merged and {len(prs) - merged} open pull requests, plus {len(issues)} issues, "
        f"across {len(repos)} projects**, including "
        + ", ".join(f"[{r.split('/')[1]}](https://github.com/{r})" for r in top)
        + ". Updated daily.",
        "",
        "| Project | Pull request | Status |",
        "|---|---|---|",
    ]
    lines += [row(p, "Merged" if p["pull_request"]["merged_at"] else "In review") for p in prs[:MAX_ROWS]]
    lines += ["", search_link("pr", len(prs), "pull requests"), "",
              "| Project | Issue | Status |", "|---|---|---|"]
    for i in issues[:MAX_ROWS]:
        status = "Open" if i["state"] == "open" else ("Resolved" if i.get("state_reason") == "completed" else "Closed")
        lines.append(row(i, status))
    lines += ["", search_link("issue", len(issues), "issues")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def main() -> None:
    text = README.read_text(encoding="utf-8")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{render()}\n{END}{tail}", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
