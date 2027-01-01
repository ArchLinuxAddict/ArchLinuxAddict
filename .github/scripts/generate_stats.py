#!/usr/bin/env python3
"""Generate self-hosted GitHub snapshot + language-mix SVGs for the profile README.

Uses only the Python standard library. Data comes from the public GitHub REST API
(authenticated with GITHUB_TOKEN when provided). Writes four files into the
output directory: stats-dark.svg, stats-light.svg, langs-dark.svg, langs-light.svg.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

API = "https://api.github.com"
USER = os.environ.get("GITHUB_USER", "ArchLinuxAddict").strip()
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
OUT.mkdir(parents=True, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

DARK = {
    "bg": "#0d1524",
    "tile": "#161b22",
    "stroke": "#30363d",
    "line": "#21262d",
    "track": "#21262d",
    "text": "#f0f6fc",
    "sub": "#c9d1d9",
    "muted": "#8b949e",
    "accent": "#58a6ff",
}
LIGHT = {
    "bg": "#ffffff",
    "tile": "#f6f8fa",
    "stroke": "#d0d7de",
    "line": "#eaeef2",
    "track": "#eaeef2",
    "text": "#1f2328",
    "sub": "#24292f",
    "muted": "#57606a",
    "accent": "#0969da",
}
LANG_COLORS_DARK = {
    "Python": "#4B8BBE",
    "Kotlin": "#A97BFF",
    "Java": "#F0883E",
    "Shell": "#3FB950",
    "PowerShell": "#58A6FF",
    "YARA": "#D29922",
    "HTML": "#E34C26",
    "Makefile": "#6E7781",
    "Smali": "#8B949E",
    "Other": "#8B949E",
}
LANG_COLORS_LIGHT = {
    "Python": "#3572A5",
    "Kotlin": "#8250DF",
    "Java": "#BC4C00",
    "Shell": "#1A7F37",
    "PowerShell": "#0969DA",
    "YARA": "#9A6700",
    "HTML": "#BC4C00",
    "Makefile": "#6E7781",
    "Smali": "#6E7781",
    "Other": "#6E7781",
}


def api_get(path):
    req = urllib.request.Request(API + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", f"{USER}-profile-stats")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as exc:
            last_error = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GitHub API request failed for {path}: {last_error}")


def fmt(value):
    return f"{int(value):,}"


def collect():
    user = api_get(f"/users/{USER}")
    repos_raw = api_get(f"/users/{USER}/repos?per_page=100&type=owner&sort=updated")
    repos = [
        r for r in repos_raw
        if not r.get("fork")
        and not r.get("private")
        and r.get("name", "").lower() != USER.lower()
    ]

    stars = sum(r.get("stargazers_count", 0) for r in repos)
    forks = sum(r.get("forks_count", 0) for r in repos)
    releases = 0
    downloads = 0
    languages = {}

    for repo in repos:
        name = repo["name"]
        try:
            rels = api_get(f"/repos/{USER}/{name}/releases?per_page=100")
            releases += len(rels)
            for rel in rels:
                for asset in rel.get("assets", []) or []:
                    downloads += int(asset.get("download_count", 0) or 0)
        except Exception as exc:  # noqa: BLE001
            print(f"warning: releases lookup failed for {name}: {exc}", file=sys.stderr)
        try:
            langs = api_get(f"/repos/{USER}/{name}/languages")
            for lang, size in langs.items():
                languages[lang] = languages.get(lang, 0) + int(size)
        except Exception as exc:  # noqa: BLE001
            print(f"warning: languages lookup failed for {name}: {exc}", file=sys.stderr)

    return {
        "projects": len(repos),
        "stars": stars,
        "forks": forks,
        "releases": releases,
        "downloads": downloads,
        "followers": int(user.get("followers", 0)),
        "languages": languages,
    }


def build_stats_svg(metrics, theme, updated):
    tiles = [
        ("PROJECTS", fmt(metrics["projects"])),
        ("STARS", fmt(metrics["stars"])),
        ("FORKS", fmt(metrics["forks"])),
        ("RELEASES", fmt(metrics["releases"])),
        ("DOWNLOADS", fmt(metrics["downloads"])),
        ("FOLLOWERS", fmt(metrics["followers"])),
    ]
    parts = []
    for i, (label, value) in enumerate(tiles):
        x = 22 + (i % 3) * 128
        y = 50 + (i // 3) * 72
        parts.append(
            f'<rect x="{x}" y="{y}" width="120" height="64" rx="8" fill="{theme["tile"]}" stroke="{theme["stroke"]}" stroke-width="1"/>'
            f'<text x="{x + 12}" y="{y + 20}" class="mono" font-size="9" letter-spacing="1.1" fill="{theme["muted"]}">{label}</text>'
            f'<text x="{x + 12}" y="{y + 49}" class="sans" font-size="23" font-weight="700" fill="{theme["text"]}">{escape(value)}</text>'
        )
    desc = (
        f'{metrics["projects"]} public projects, {metrics["stars"]} stars, {metrics["forks"]} forks, '
        f'{metrics["releases"]} releases, {metrics["downloads"]} release downloads, '
        f'{metrics["followers"]} followers. Updated {updated}.'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 200" width="420" height="200" role="img" aria-labelledby="stats-title stats-desc">
  <title id="stats-title">GitHub snapshot for {escape(USER)}</title>
  <desc id="stats-desc">{escape(desc)}</desc>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="419" height="199" rx="12" fill="{theme["bg"]}" stroke="{theme["stroke"]}" stroke-width="1"/>
  <text x="22" y="27" class="mono" font-size="10.5" letter-spacing="1.5" fill="{theme["accent"]}">GITHUB SNAPSHOT</text>
  <text x="398" y="27" text-anchor="end" class="mono" font-size="9" fill="{theme["muted"]}">updated {escape(updated)}</text>
  <line x1="22" y1="39" x2="398" y2="39" stroke="{theme["line"]}" stroke-width="1"/>
  {"".join(parts)}
</svg>
'''


def build_langs_svg(lang_rows, total_bytes, theme, colors):
    rows = []
    desc_bits = []
    for i, (lang, size) in enumerate(lang_rows):
        pct = (100.0 * size / total_bytes) if total_bytes else 0.0
        pct_label = f"{pct:.1f}%"
        desc_bits.append(f"{lang} {pct_label}")
        color = colors.get(lang, colors["Other"])
        y = 48 + i * 24
        bar_w = max(4.0, round(358 * pct / 100.0, 1))
        rows.append(
            f'<circle cx="26" cy="{y + 7}" r="4" fill="{color}"/>'
            f'<text x="38" y="{y + 11}" class="sans" font-size="11.5" fill="{theme["text"]}">{escape(lang)}</text>'
            f'<text x="398" y="{y + 11}" text-anchor="end" class="mono" font-size="9.5" fill="{theme["muted"]}">{pct_label}</text>'
            f'<rect x="38" y="{y + 15}" width="360" height="5" rx="2.5" fill="{theme["track"]}"/>'
            f'<rect x="38" y="{y + 15}" width="{bar_w}" height="5" rx="2.5" fill="{color}"/>'
        )
    desc = "Language mix by repository bytes across public projects: " + ", ".join(desc_bits) + "."
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 200" width="420" height="200" role="img" aria-labelledby="langs-title langs-desc">
  <title id="langs-title">Language mix for {escape(USER)}</title>
  <desc id="langs-desc">{escape(desc)}</desc>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="419" height="199" rx="12" fill="{theme["bg"]}" stroke="{theme["stroke"]}" stroke-width="1"/>
  <text x="22" y="27" class="mono" font-size="10.5" letter-spacing="1.5" fill="{theme["accent"]}">LANGUAGE MIX</text>
  <text x="398" y="27" text-anchor="end" class="mono" font-size="9" fill="{theme["muted"]}">by repository bytes</text>
  <line x1="22" y1="39" x2="398" y2="39" stroke="{theme["line"]}" stroke-width="1"/>
  {"".join(rows)}
</svg>
'''


def main():
    metrics = collect()
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    langs = sorted(metrics["languages"].items(), key=lambda kv: kv[1], reverse=True)
    top = langs[:5]
    rest = sum(size for _, size in langs[5:])
    rows = list(top)
    if rest:
        rows.append(("Other", rest))
    total_bytes = sum(size for _, size in rows) or 1

    (OUT / "stats-dark.svg").write_text(build_stats_svg(metrics, DARK, updated), encoding="utf-8")
    (OUT / "stats-light.svg").write_text(build_stats_svg(metrics, LIGHT, updated), encoding="utf-8")
    (OUT / "langs-dark.svg").write_text(build_langs_svg(rows, total_bytes, DARK, LANG_COLORS_DARK), encoding="utf-8")
    (OUT / "langs-light.svg").write_text(build_langs_svg(rows, total_bytes, LIGHT, LANG_COLORS_LIGHT), encoding="utf-8")

    print(json.dumps({"updated": updated, "metrics": {k: v for k, v in metrics.items() if k != "languages"}, "languages": rows}, indent=2))


if __name__ == "__main__":
    main()
