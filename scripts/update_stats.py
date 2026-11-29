"""Refresh the GitHub statistics cards used by README.md.

Each card is downloaded from its public service, checked, and saved into
assets/stats/. If a service is down or returns an error card, the previous
copy is kept, so the profile never shows a broken image.

Runs daily through .github/workflows/update-stats.yml and can also be run
locally:  python scripts/update_stats.py
Only the Python standard library is used.
"""
from __future__ import annotations

import os
import re
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "thirumalai11")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "stats"

# Palette: cream / terracotta / sage
CARD, TERRA, SAGE, TEXT, BORDER, MUTED = "FFFFFF", "D97757", "244C46", "25332D", "E8D8C5", "6B7A72"

GRS = "https://github-readme-stats.vercel.app/api"
THEME = (f"bg_color={CARD}&title_color={TERRA}&text_color={TEXT}&icon_color={SAGE}"
         f"&border_color={BORDER}&ring_color={TERRA}&border_radius=18")

CARDS = {
    "stats.svg": f"{GRS}?username={USERNAME}&show_icons=true"
                 f"&custom_title=GitHub%20Stats&disable_animations=true&{THEME}",
    "top-langs.svg": f"{GRS}/top-langs/?username={USERNAME}&layout=compact&langs_count=8"
                     f"&card_width=495&custom_title=Most%20Used%20Languages&disable_animations=true&{THEME}",
    "streak.svg": (f"https://streak-stats.demolab.com/?user={USERNAME}&background={CARD}&border={BORDER}"
                   f"&stroke={BORDER}&ring={TERRA}&fire={TERRA}&currStreakNum={SAGE}&sideNums={SAGE}"
                   f"&currStreakLabel={TERRA}&sideLabels={TEXT}&dates={MUTED}&border_radius=18&disable_animations=true"),
}
CHART_URL = f"https://ghchart.rshah.org/2F7D5B/{USERNAME}"

# Text that services put on their error cards.
ERROR_MARKERS = ("something went wrong", "could not be found", "rate limit",
                 "maximum retries", "not found", "bad credentials", "invalid username")


def fetch(url: str) -> str | None:
    req = urllib.request.Request(url, headers={"User-Agent": "github-profile-stats-updater"})
    try:
        with urllib.request.urlopen(req, timeout=40) as resp:
            ctype = resp.headers.get("Content-Type", "")
            body = resp.read().decode("utf-8", errors="replace")
            if resp.status != 200 or "svg" not in ctype:
                print(f"  ! unexpected response {resp.status} {ctype}")
                return None
    except Exception as exc:  # network errors, HTTP errors, timeouts
        print(f"  ! request failed: {exc}")
        return None
    if "<svg" not in body or "</svg>" not in body:
        print("  ! response is not a complete SVG")
        return None
    visible = re.sub(r"<style.*?</style>", "", body, flags=re.S | re.I)
    visible = re.sub(r"<[^>]+>", " ", visible).lower()
    for marker in ERROR_MARKERS:
        if marker in visible:
            print(f"  ! error card detected ({marker!r})")
            return None
    return body


def wrap_chart(raw: str) -> str:
    """Place the ghchart contribution grid inside a card that matches the theme."""
    inner = re.search(r"<svg[^>]*>(.*)</svg>", raw, flags=re.S).group(1)
    inner = (inner.replace("#EEEEEE", "#EFE7DA").replace("#eeeeee", "#EFE7DA")
                  .replace("#767676", f"#{MUTED}"))
    w, h = 760, 190
    legend_colors = ["#EFE7DA", "#B5D3C4", "#7DB39A", "#4E9675", "#2F7D5B"]
    legend = "".join(
        f'<rect x="{w - 150 + i * 16}" y="{h - 26}" width="11" height="11" rx="2" fill="{c}"/>'
        for i, c in enumerate(legend_colors)
    )
    font = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{USERNAME} contribution graph for the last 12 months</title>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="#{CARD}" stroke="#{BORDER}" stroke-width="2"/>
  <text x="28" y="38" font-family="{font}" font-size="18" font-weight="600" fill="#{TERRA}">Contribution Graph</text>
  <text x="{w - 28}" y="38" text-anchor="end" font-family="{font}" font-size="13" fill="#{MUTED}">Last 12 months</text>
  <g transform="translate(48 52)">{inner}</g>
  <text x="{w - 158}" y="{h - 16}" text-anchor="end" font-family="{font}" font-size="11" fill="#{MUTED}">Less</text>
  {legend}
  <text x="{w - 64}" y="{h - 16}" font-family="{font}" font-size="11" fill="#{MUTED}">More</text>
</svg>
'''


def save(name: str, content: str | None) -> bool:
    path = OUT / name
    if content is None:
        state = "kept previous copy" if path.exists() else "NO COPY AVAILABLE"
        print(f"  -> {name}: {state}")
        return path.exists()
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"  -> {name}: updated")
    return True


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    ok = True
    for name, url in CARDS.items():
        print(f"Fetching {name}")
        ok &= save(name, fetch(url))
    print("Fetching contributions.svg")
    raw = fetch(CHART_URL)
    ok &= save("contributions.svg", wrap_chart(raw) if raw else None)
    # Fail only when a card has never been generated, so the README would show a broken image.
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
