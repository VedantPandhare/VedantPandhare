"""Render the GitHub contribution calendar as an animated neural network SVG.

Each week is a layer, each day a neuron. Neuron size and colour follow the
contribution level, active days in neighbouring weeks are wired together, and
a red "forward pass" sweeps across the year.

Usage:
    GITHUB_TOKEN=... python scripts/neural_contributions.py --user NAME --out dist/neural-contributions.svg
    python scripts/neural_contributions.py --input contrib.json --out preview.svg
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel weekday } }
      }
    }
  }
}
"""

# Theme: matches the black / white / red profile banner.
BG = "#0a0a0a"
BORDER = "#262626"
EDGE = "#404040"
RED = "#dc2626"
TEXT = "#a3a3a3"
MUTED = "#525252"
LEVELS = {
    "NONE": {"r": 2.2, "fill": "#1c1c1c", "stroke": "none"},
    "FIRST_QUARTILE": {"r": 3.6, "fill": BG, "stroke": "#737373"},
    "SECOND_QUARTILE": {"r": 4.3, "fill": "#a3a3a3", "stroke": "none"},
    "THIRD_QUARTILE": {"r": 5.0, "fill": "#fafafa", "stroke": "none"},
    "FOURTH_QUARTILE": {"r": 5.6, "fill": RED, "stroke": "none"},
}

WIDTH, HEIGHT = 900, 250
LEFT, TOP = 40, 70
COL_GAP, ROW_GAP = 15.6, 20
DURATION = 9.0   # seconds for one full sweep + rest
SWEEP = 0.7      # share of DURATION spent sweeping across the year


def fetch(user: str, token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": user}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def calendar_from(payload: dict) -> dict:
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def render(cal: dict) -> str:
    weeks = cal["weeks"]
    total = cal["totalContributions"]
    n_cols = len(weeks)

    def pos(col: int, row: int) -> tuple[float, float]:
        return LEFT + col * COL_GAP, TOP + row * ROW_GAP

    def delay(col: int) -> float:
        return round(col / max(n_cols - 1, 1) * DURATION * SWEEP, 3)

    active = [
        [d["weekday"] for d in w["contributionDays"] if d["contributionCount"] > 0]
        for w in weeks
    ]

    # Wire each active neuron to the two nearest active neurons in the next active week.
    edges: list[str] = []
    for col in range(n_cols):
        if not active[col]:
            continue
        # Only wire across short gaps so quiet months stay visibly quiet.
        nxt = next((c for c in range(col + 1, min(col + 4, n_cols)) if active[c]), None)
        if nxt is None:
            continue
        for row in active[col]:
            targets = sorted(active[nxt], key=lambda r: (abs(r - row), r))[:2]
            x1, y1 = pos(col, row)
            for t in targets:
                x2, y2 = pos(nxt, t)
                edges.append(
                    f'<line class="e" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                    f'style="animation-delay:{delay(col)}s"/>'
                )

    neurons: list[str] = []
    sparks: list[str] = []
    for col, w in enumerate(weeks):
        for d in w["contributionDays"]:
            lv = LEVELS[d["contributionLevel"]]
            x, y = pos(col, d["weekday"])
            cls = "n" if d["contributionCount"] > 0 else "z"
            style = f' style="animation-delay:{delay(col)}s"' if cls == "n" else ""
            stroke = f' stroke="{lv["stroke"]}" stroke-width="1.4"' if lv["stroke"] != "none" else ""
            title = f'<title>{d["date"]}: {d["contributionCount"]} contributions</title>'
            neurons.append(
                f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{lv["r"]}" '
                f'fill="{lv["fill"]}"{stroke}{style}>{title}</circle>'
            )
            if cls == "n":
                # red spark that flashes as the forward pass reaches this day
                sparks.append(
                    f'<circle class="s" cx="{x:.1f}" cy="{y:.1f}" r="{lv["r"] + 1.5}"{style}/>'
                )

    span_x = (n_cols - 1) * COL_GAP
    legend_x = WIDTH - 40 - 150
    legend = "".join(
        f'<circle cx="{legend_x + 40 + i * 16}" cy="{HEIGHT - 26}" r="{v["r"]}" fill="{v["fill"]}"'
        + (f' stroke="{v["stroke"]}" stroke-width="1.4"' if v["stroke"] != "none" else "")
        + "/>"
        for i, v in enumerate(LEVELS.values())
    )
    sweep_pct = SWEEP * 100

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
<style>
.e{{stroke:{EDGE};stroke-width:0.8;stroke-opacity:0.45;animation:ef {DURATION}s linear infinite}}
.n{{transform-box:fill-box;transform-origin:center;animation:nf {DURATION}s ease-out infinite}}
.s{{fill:{RED};opacity:0;transform-box:fill-box;transform-origin:center;animation:sf {DURATION}s ease-out infinite}}
.scan{{animation:sc {DURATION}s linear infinite}}
@keyframes nf{{0%{{transform:scale(1)}}2%{{transform:scale(1.6)}}9%{{transform:scale(1)}}100%{{transform:scale(1)}}}}
@keyframes sf{{0%{{opacity:0;transform:scale(1)}}2%{{opacity:0.95;transform:scale(1.6)}}9%{{opacity:0;transform:scale(1)}}100%{{opacity:0;transform:scale(1)}}}}
@keyframes ef{{0%{{stroke:{RED};stroke-opacity:0.9}}8%{{stroke:{EDGE};stroke-opacity:0.45}}100%{{stroke:{EDGE};stroke-opacity:0.45}}}}
@keyframes sc{{0%{{transform:translateX(0);opacity:0}}3%{{opacity:1}}{sweep_pct - 3:.0f}%{{opacity:1}}{sweep_pct:.0f}%{{transform:translateX({span_x:.1f}px);opacity:0}}100%{{transform:translateX({span_x:.1f}px);opacity:0}}}}
</style>
<defs>
<linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset="1" stop-color="{RED}" stop-opacity="0.35"/>
</linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
<path d="M32 0 L0 0 0 32" fill="none" stroke="#ffffff" stroke-opacity="0.03"/>
</pattern>
</defs>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="{BG}"/>
<rect width="{WIDTH}" height="{HEIGHT}" rx="16" fill="url(#grid)"/>
<rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="15.5" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
<g font-family="Segoe UI, Helvetica, Arial, sans-serif">
<rect x="40" y="30" width="24" height="3" rx="1.5" fill="{RED}"/>
<text x="74" y="36" fill="{TEXT}" font-size="12" letter-spacing="4">CONTRIBUTION NETWORK</text>
<text x="{WIDTH - 40}" y="36" fill="#e5e5e5" font-size="13" text-anchor="end"><tspan font-weight="700">{total}</tspan> contributions in the last year</text>
<text x="40" y="{HEIGHT - 22}" fill="{MUTED}" font-size="11">each layer is a week, each neuron a day</text>
<text x="{legend_x}" y="{HEIGHT - 22}" fill="{MUTED}" font-size="11">less</text>
<text x="{legend_x + 40 + 5 * 16 + 4}" y="{HEIGHT - 22}" fill="{MUTED}" font-size="11">more</text>
</g>
{legend}
<rect class="scan" x="{LEFT - 40}" y="{TOP - 14}" width="40" height="{6 * ROW_GAP + 28}" fill="url(#scan)"/>
<g>{''.join(edges)}</g>
<g>{''.join(neurons)}</g>
<g>{''.join(sparks)}</g>
</svg>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER"))
    ap.add_argument("--input", help="saved GraphQL JSON instead of calling the API")
    ap.add_argument("--out", default="dist/neural-contributions.svg")
    args = ap.parse_args()

    if args.input:
        with open(args.input, encoding="utf-8") as f:
            payload = json.load(f)
    else:
        payload = fetch(args.user, os.environ["GITHUB_TOKEN"])

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(render(calendar_from(payload)))


if __name__ == "__main__":
    main()
