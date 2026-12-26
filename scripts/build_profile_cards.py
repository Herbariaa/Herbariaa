#!/usr/bin/env python3
"""Build local, cache-free SVG cards for the GitHub profile README."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path


LOGIN = "Herbariaa"
API = "https://api.github.com"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

LANGUAGE_COLORS = {
    "Python": "#3776AB",
    "Astro": "#FF5D01",
    "Vue": "#41B883",
    "TypeScript": "#3178C6",
    "C++": "#00599C",
    "Cuda": "#76B900",
    "Other": "#8b949e",
}


def request_json(url: str, token: str | None) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-cards"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def graphql(query: str, variables: dict, token: str | None) -> dict:
    headers = {"Accept": "application/json", "User-Agent": "profile-cards"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={**headers, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])
    return payload["data"]


def svg_header(width: int, height: int) -> list[str]:
    return [
        f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'xmlns="http://www.w3.org/2000/svg" role="img">',
        "<style>text{font-family:'Segoe UI',Ubuntu,Helvetica,Arial,sans-serif;}</style>",
        f'<rect x="0.5" y="0.5" rx="6" width="{width - 1}" height="{height - 1}" '
        'fill="#0d1117" stroke="#30363d" stroke-width="1"/>',
    ]


def build_snapshot(
    public_repos: int,
    contributions: int,
    years: int,
    top_languages: list[tuple[str, int]],
) -> str:
    top_text = " · ".join(f"{name} {count}" for name, count in top_languages)
    lines = svg_header(470, 232)
    lines += [
        '<text x="25" y="40" fill="#58a6ff" font-size="18" font-weight="700">Open-source snapshot</text>',
        '<text x="25" y="59" fill="#8b949e" font-size="11">public repositories · last 12 months</text>',
        '<line x1="25" y1="66" x2="445" y2="66" stroke="#30363d" stroke-width="1"/>',
        f'<text x="25" y="110" fill="#58a6ff" font-size="34" font-weight="800">{public_repos}</text>',
        '<text x="70" y="99" fill="#c9d1d9" font-size="13.5">public repositories</text>',
        f'<text x="70" y="117" fill="#8b949e" font-size="12.5">{contributions:,} contributions in the last year</text>',
        f'<text x="25" y="148" fill="#c9d1d9" font-size="13">{years} contribution years</text>',
        f'<text x="25" y="171" fill="#8b949e" font-size="12.5">Top repo languages: {html.escape(top_text)}</text>',
        '<text x="25" y="195" fill="#8b949e" font-size="11.5">Selected: ai-prod-bench · docrag · invest-opt-engine</text>',
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def build_languages(public_repos: int, rows: list[tuple[str, int]]) -> str:
    max_count = max((count for _, count in rows), default=1)
    bar_x = 142
    max_width = 210
    lines = svg_header(470, 232)
    lines += [
        '<text x="25" y="40" fill="#58a6ff" font-size="18" font-weight="700">Top Languages by Repo</text>',
        f'<text x="25" y="59" fill="#8b949e" font-size="11">primary language per public repository · {public_repos} repos</text>',
        '<line x1="25" y1="66" x2="445" y2="66" stroke="#30363d" stroke-width="1"/>',
    ]
    y = 94
    for name, count in rows:
        color = LANGUAGE_COLORS.get(name, "#8b949e")
        width = max(8, round(max_width * count / max_count))
        lines += [
            f'<text x="25" y="{y + 13}" fill="#c9d1d9" font-size="13">{html.escape(name)}</text>',
            f'<rect x="{bar_x}" y="{y}" rx="4" width="{max_width}" height="17" fill="#21262d"/>',
            f'<rect x="{bar_x}" y="{y}" rx="4" width="{width}" height="17" fill="{color}"/>',
            f'<text x="445" y="{y + 13}" fill="#8b949e" font-size="13" text-anchor="end">{count}</text>',
        ]
        y += 31
    return "\n".join(lines + ["</svg>"]) + "\n"


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    user = request_json(f"{API}/users/{LOGIN}", token)
    repos = request_json(f"{API}/users/{LOGIN}/repos?per_page=100&type=owner", token)
    public = [r for r in repos if not r.get("private") and not r.get("fork")]
    public_repos = len(public)

    data = graphql(
        "query($login: String!) { user(login: $login) { "
        "contributionsCollection { contributionCalendar { totalContributions } contributionYears } } }",
        {"login": LOGIN},
        token,
    )
    contributions = data["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    years = len(data["user"]["contributionsCollection"]["contributionYears"])

    counts = Counter(r["language"] for r in public if r.get("language"))
    top = counts.most_common(3)
    other = public_repos - sum(count for _, count in top)
    rows = top + ([("Other", other)] if other else [])

    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "contributions-snapshot.svg").write_text(
        build_snapshot(public_repos, contributions, years, rows), encoding="utf-8"
    )
    (ASSETS / "top-languages.svg").write_text(
        build_languages(public_repos, rows), encoding="utf-8"
    )
    print(
        f"{date.today().isoformat()}: {public_repos} public repos, "
        f"{contributions} contributions last year, {years} years, {rows}"
    )


if __name__ == "__main__":
    main()
