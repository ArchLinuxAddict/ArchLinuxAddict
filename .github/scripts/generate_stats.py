#!/usr/bin/env python3
"""Generate self-hosted SVGs for the ArchLinuxAddict profile README.

Uses only the Python standard library and the public GitHub REST API
(authenticated with GITHUB_TOKEN when provided). Writes into the output dir:

  stats-dark.svg / stats-light.svg       — profile metrics snapshot
  langs-dark.svg / langs-light.svg       — language mix bar chart
  card-<repo>-dark.svg / -light.svg      — live stat cards for featured repos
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
    "bg2": "#101a2e",
    "tile": "#161b22",
    "stroke": "#30363d",
    "line": "#21262d",
    "track": "#21262d",
    "grid": "#30363d",
    "glow": "#1f6feb",
    "text": "#f0f6fc",
    "sub": "#c9d1d9",
    "muted": "#8b949e",
    "accent": "#58a6ff",
    "accent2": "#a371f7",
    "star": "#d29922",
    "pill_bg": "#10233f",
    "pill_stroke": "#1f4d8a",
}
LIGHT = {
    "bg": "#ffffff",
    "bg2": "#f8fbff",
    "tile": "#f6f8fa",
    "stroke": "#d0d7de",
    "line": "#eaeef2",
    "track": "#eaeef2",
    "grid": "#d0d7de",
    "glow": "#0969da",
    "text": "#1f2328",
    "sub": "#424a53",
    "muted": "#57606a",
    "accent": "#0969da",
    "accent2": "#8250df",
    "star": "#9a6700",
    "pill_bg": "#ddf4ff",
    "pill_stroke": "#9ecbff",
}
LANG_COLORS_DARK = {
    "Python": "#4b8bbe",
    "Kotlin": "#a97bff",
    "Java": "#f0883e",
    "Blood": "#db61a2",
    "Shell": "#3fb950",
    "PowerShell": "#58a6ff",
    "YARA": "#d29922",
    "HTML": "#e34c26",
    "Makefile": "#6e7781",
    "Smali": "#8b949e",
    "Other": "#8b949e",
}
LANG_COLORS_LIGHT = {
    "Python": "#3572a5",
    "Kotlin": "#8250df",
    "Java": "#bc4c00",
    "Blood": "#bf3989",
    "Shell": "#1a7f37",
    "PowerShell": "#0969da",
    "YARA": "#9a6700",
    "HTML": "#bc4c00",
    "Makefile": "#6e7781",
    "Smali": "#6e7781",
    "Other": "#6e7781",
}

FEATURED = [
    {
        "repo": "fgcam",
        "category": "ANDROID MODULE",
        "language": "Java",
        "lines": [
            "Xposed virtual camera for Android 7+ — Camera1/Camera2 preview",
            "and photo replacement with GL renderer and per-app profiles.",
        ],
    },
    {
        "repo": "fg-unpack",
        "category": "RE TOOLING",
        "language": "Blood",
        "lines": [
            "Native Blood CLI repairing APKEditor 1.4.9 p -dex-level 1 APKs:",
            "DEX payloads, manifest, resources, ZIP. Linux x86-64 + Termux.",
        ],
    },
    {
        "repo": "repairipfix",
        "category": "LSPOSED MODULE",
        "language": "Kotlin",
        "lines": [
            "Bypasses Google PairIP licensing and startup-VM anti-tamper",
            "for supported apps; built-in profiles for three apps.",
        ],
    },
    {
        "repo": "recklesshook",
        "category": "LSPOSED MODULE",
        "language": "Kotlin",
        "lines": [
            "Overlays Reckless chess analysis on Chess.com and Checkmate:",
            "arrows, eval bar, MultiPV, with a bundled arm64 UCI engine.",
        ],
    },
    {
        "repo": "dex2c-recovery-toolkit",
        "category": "RE TOOLING",
        "language": "Python",
        "fallback_version": "v1.0.0 beta",
        "lines": [
            "Dex2C-protected APK recovery pipeline: DEX/ELF inventory,",
            "JNI mapping, validation, and SHA-256 provenance manifests.",
        ],
    },
    {
        "repo": "android-shazhudao-rat",
        "category": "MALWARE RESEARCH",
        "language": "YARA",
        "right_override": "IOCs · YARA · runbook",
        "lines": [
            'Teardown of the 杀猪刀 / 朱雀 Android RAT spread as "TikTok Pro":',
            "V8 shell, nmmp VM, Go engine, C2, IOCs, YARA, removal runbook.",
        ],
    },
]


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

    stars = 0
    forks = 0
    releases = 0
    downloads = 0
    languages = {}
    details = {}

    for repo in repos:
        name = repo["name"]
        r_stars = int(repo.get("stargazers_count", 0) or 0)
        r_forks = int(repo.get("forks_count", 0) or 0)
        r_license = ((repo.get("license") or {}).get("spdx_id") or "")
        if r_license == "NOASSERTION":
            r_license = ""
        r_releases = 0
        r_downloads = 0
        r_latest = ""
        try:
            rels = api_get(f"/repos/{USER}/{name}/releases?per_page=100")
            r_releases = len(rels)
            r_latest = rels[0].get("tag_name", "") if rels else ""
            for rel in rels:
                for asset in rel.get("assets", []) or []:
                    r_downloads += int(asset.get("download_count", 0) or 0)
        except Exception as exc:  # noqa: BLE001
            print(f"warning: releases lookup failed for {name}: {exc}", file=sys.stderr)
        try:
            langs = api_get(f"/repos/{USER}/{name}/languages")
            for lang, size in langs.items():
                languages[lang] = languages.get(lang, 0) + int(size)
        except Exception as exc:  # noqa: BLE001
            print(f"warning: languages lookup failed for {name}: {exc}", file=sys.stderr)
            langs = {}

        stars += r_stars
        forks += r_forks
        releases += r_releases
        downloads += r_downloads
        details[name] = {
            "stars": r_stars,
            "forks": r_forks,
            "license": r_license,
            "releases": r_releases,
            "downloads": r_downloads,
            "latest_tag": r_latest,
            "languages": langs,
        }

    return {
        "projects": len(repos),
        "stars": stars,
        "forks": forks,
        "releases": releases,
        "downloads": downloads,
        "followers": int(user.get("followers", 0)),
        "languages": languages,
        "details": details,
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


def build_card_svg(cfg, detail, theme, colors):
    repo = cfg["repo"]
    category = cfg["category"]
    lines = cfg["lines"]
    language = cfg.get("language") or ""
    license_name = cfg.get("license", detail.get("license", ""))
    version = detail.get("latest_tag") or cfg.get("fallback_version", "")
    right_parts = [p for p in (version, license_name) if p]
    right_text = cfg.get("right_override") or " · ".join(right_parts)
    stars = int(detail.get("stars", 0) or 0)
    downloads = int(detail.get("downloads", 0) or 0)
    lang_color = colors.get(language, colors["Other"])

    pill_w = round(len(category) * 6.4 + 22)

    lang_w = len(language) * 5.9
    lang_dot_x = 402 - lang_w - 8
    lang_markup = (
        f'<circle cx="{lang_dot_x:.1f}" cy="27" r="3.5" fill="{lang_color}"/>'
        f'<text x="402" y="31" text-anchor="end" class="sans" font-size="10.5" fill="{theme["muted"]}">{escape(language)}</text>'
        if language else ""
    )

    desc_markup = "".join(
        f'<text x="18" y="{88 + idx * 18}" class="sans" font-size="11.5" fill="{theme["sub"]}">{escape(line)}</text>'
        for idx, line in enumerate(lines[:2])
    )

    meta_parts = []
    cursor = 18.0
    if stars > 0:
        stars_txt = fmt(stars)
        meta_parts.append(
            f'<g transform="translate({cursor:.1f}, 139.5)">'
            f'<path d="M6 0.9l1.64 3.32 3.66.53-2.65 2.58.63 3.65L6 9.26 2.72 10.98l.63-3.65L.7 4.75l3.66-.53z" fill="{theme["star"]}"/>'
            f'</g>'
            f'<text x="{cursor + 16:.1f}" y="151" class="mono" font-size="9.5" fill="{theme["muted"]}">{escape(stars_txt)}</text>'
        )
        cursor += 16 + len(stars_txt) * 5.8 + 14
    if downloads > 0:
        dl_txt = fmt(downloads)
        meta_parts.append(
            f'<g transform="translate({cursor:.1f}, 140)">'
            f'<path d="M6 1.2v6.3M6 7.5L3.6 5.1M6 7.5l2.4-2.4M1.6 10.2v1h8.8v-1" fill="none" stroke="{theme["accent"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</g>'
            f'<text x="{cursor + 16:.1f}" y="151" class="mono" font-size="9.5" fill="{theme["muted"]}">{escape(dl_txt)}</text>'
        )

    right_markup = (
        f'<text x="402" y="151" text-anchor="end" class="mono" font-size="9.5" fill="{theme["muted"]}">{escape(right_text)}</text>'
        if right_text else ""
    )

    desc_alt = (
        f"{repo} — {category.title()}: {' '.join(lines)} "
        f"Language: {language}. {right_text}. Stars: {stars}. Release downloads: {downloads}."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 176" width="420" height="176" role="img" aria-labelledby="card-title-{escape(repo)} card-desc-{escape(repo)}">
  <title id="card-title-{escape(repo)}">{escape(repo)} — {escape(category)}</title>
  <desc id="card-desc-{escape(repo)}">{escape(desc_alt)}</desc>
  <defs>
    <linearGradient id="bg-{escape(repo)}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{theme["bg"]}"/>
      <stop offset="100%" stop-color="{theme["bg2"]}"/>
    </linearGradient>
    <linearGradient id="accent-{escape(repo)}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{theme["accent"]}"/>
      <stop offset="100%" stop-color="{theme["accent2"]}"/>
    </linearGradient>
    <radialGradient id="glow-{escape(repo)}" cx="12%" cy="0%" r="70%">
      <stop offset="0%" stop-color="{theme["glow"]}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{theme["glow"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid-{escape(repo)}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{theme["grid"]}" stroke-width="0.5" stroke-opacity="0.28"/>
    </pattern>
    <clipPath id="clip-{escape(repo)}">
      <rect x="1" y="1" width="418" height="174" rx="12" ry="12"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
  </style>
  <g clip-path="url(#clip-{escape(repo)})">
    <rect width="420" height="176" fill="url(#bg-{escape(repo)})"/>
    <rect width="420" height="176" fill="url(#grid-{escape(repo)})"/>
    <rect width="420" height="176" fill="url(#glow-{escape(repo)})"/>
    <rect x="0" y="0" width="420" height="2.5" fill="url(#accent-{escape(repo)})"/>
    <rect x="18" y="15" width="{pill_w}" height="21" rx="10.5" fill="{theme["pill_bg"]}" stroke="{theme["pill_stroke"]}" stroke-width="1"/>
    <text x="29" y="29" class="mono" font-size="9" letter-spacing="1" fill="{theme["accent"]}">{escape(category)}</text>
    {lang_markup}
    <text x="18" y="64" class="sans" font-size="19.5" font-weight="700" fill="{theme["text"]}">{escape(repo)}</text>
    {desc_markup}
    <line x1="18" y1="124" x2="402" y2="124" stroke="{theme["line"]}" stroke-width="1"/>
    {"".join(meta_parts)}
    {right_markup}
  </g>
  <rect x="1" y="1" width="418" height="174" rx="12" ry="12" fill="none" stroke="{theme["stroke"]}" stroke-width="1.2"/>
</svg>
'''


def main():
    metrics = collect()
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    details = metrics.pop("details")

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

    card_summary = {}
    for cfg in FEATURED:
        detail = details.get(cfg["repo"])
        if detail is None:
            print(f"warning: featured repo {cfg['repo']} not found in public repos; skipping card", file=sys.stderr)
            continue
        slug = cfg["repo"]
        (OUT / f"card-{slug}-dark.svg").write_text(
            build_card_svg(cfg, detail, DARK, LANG_COLORS_DARK), encoding="utf-8"
        )
        (OUT / f"card-{slug}-light.svg").write_text(
            build_card_svg(cfg, detail, LIGHT, LANG_COLORS_LIGHT), encoding="utf-8"
        )
        card_summary[slug] = {
            "stars": detail["stars"],
            "downloads": detail["downloads"],
            "latest_tag": detail["latest_tag"],
            "license": detail["license"],
        }

    print(json.dumps({
        "updated": updated,
        "metrics": {k: v for k, v in metrics.items() if k != "languages"},
        "languages": rows,
        "cards": card_summary,
    }, indent=2))


if __name__ == "__main__":
    main()
