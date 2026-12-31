#!/usr/bin/env python3
"""Generate dual-theme self-hosted GitHub Activity & Streak SVGs from GitHub GraphQL.

Fails safely without overwriting existing SVGs if the API response is missing/empty.
Zero external widget hosts, zero third-party telemetry.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = (
    "'Google Sans Flex','Google Sans',-apple-system,BlinkMacSystemFont,"
    "'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
)
FONT_MONO = (
    "'Google Sans Code','SF Mono',ui-monospace,Menlo,Consolas,"
    "'Liberation Mono',monospace"
)

THEMES = {
    "dark": {
        "bg": "#0a0b0d",
        "surface": "#15181d",
        "text": "#f2f3f5",
        "text_sec": "#a3a9b2",
        "muted": "#8e96a3",
        "border": "rgba(255,255,255,0.10)",
        "primary": "#8ab4f8",
        "levels": ["#1b1f25", "#133463", "#0b57d0", "#4285f4", "#8ab4f8"],
    },
    "light": {
        "bg": "#f8f9fb",
        "surface": "#ffffff",
        "text": "#1e1e1e",
        "text_sec": "#595e66",
        "muted": "#586475",
        "border": "rgba(0,0,0,0.10)",
        "primary": "#0b57d0",
        "levels": ["#e8ecf2", "#cfe0fb", "#7baaf7", "#1a73e8", "#0b57d0"],
    },
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalPullRequestReviewContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""


def fetch_contributions(login: str) -> dict:
    env = os.environ.copy()
    if "GH_TOKEN" not in env and "GITHUB_TOKEN" in env:
        env["GH_TOKEN"] = env["GITHUB_TOKEN"]
    cmd = [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={GRAPHQL_QUERY}",
        "-f",
        f"login={login}",
    ]
    res = subprocess.run(cmd, check=True, capture_output=True, text=True, env=env)
    return json.loads(res.stdout)


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    """Return (current_streak, longest_streak) across chronological contributionDays."""
    longest = 0
    run = 0
    for d in days:
        if d["contributionCount"] > 0:
            run += 1
            if run > longest:
                longest = run
        else:
            run = 0

    # Current streak: allow today (last day) to still be 0 if yesterday had activity
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["contributionCount"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["contributionCount"] > 0:
        current += 1
        idx -= 1
    return current, longest


def level_for(count: int, max_count: int) -> int:
    if count <= 0:
        return 0
    if max_count <= 4:
        return min(4, count)
    ratio = count / max_count
    if ratio <= 0.22:
        return 1
    if ratio <= 0.48:
        return 2
    if ratio <= 0.76:
        return 3
    return 4


def render_activity(mode: str, t: dict, stats: dict) -> str:
    w, h = 900, 258
    weeks = stats["weeks"][-53:]
    max_count = max(
        (d["contributionCount"] for wk in weeks for d in wk["contributionDays"]),
        default=1,
    )

    metrics = [
        ("LAST 12 MO", f'{stats["total"]:,}'),
        ("COMMITS", f'{stats["commits"]:,}'),
        ("PULL REQUESTS", f'{stats["prs"]:,}'),
        ("ACTIVE DAYS", f'{stats["active_days"]}'),
        ("CURRENT STREAK", f'{stats["current_streak"]}d'),
        ("LONGEST STREAK", f'{stats["longest_streak"]}d'),
    ]

    parts = [
        f'  <defs><linearGradient id="aspec" x1="0%" y1="0%" x2="100%" y2="0%">'
        f'<stop offset="0%" stop-color="#ea4335"/>'
        f'<stop offset="30%" stop-color="#d93b7a"/>'
        f'<stop offset="64%" stop-color="#8b3fe6"/>'
        f'<stop offset="100%" stop-color="#4285f4"/>'
        f"</linearGradient></defs>",
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>',
        # Header row
        f'  <text x="28" y="30" fill="{t["primary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">GITHUB ACTIVITY · SELF-HOSTED TELEMETRY</text>',
        f'  <text x="872" y="30" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="10">UPDATED {escape(stats["updated_label"])}</text>',
        # Metric ledger strip
        f'  <line x1="28" y1="42" x2="872" y2="42" stroke="{t["border"]}" stroke-width="1"/>',
    ]

    col_w = (872 - 28) / len(metrics)
    for i, (lbl, val) in enumerate(metrics):
        mx = 28 + i * col_w
        if i > 0:
            parts.append(
                f'  <line x1="{mx - 8:.1f}" y1="50" x2="{mx - 8:.1f}" y2="86" stroke="{t["border"]}" stroke-width="1"/>'
            )
        parts.append(
            f'  <text x="{mx:.1f}" y="61" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9">{escape(lbl)}</text>'
        )
        parts.append(
            f'  <text x="{mx:.1f}" y="84" fill="{t["text"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700" letter-spacing="-0.4">{escape(val)}</text>'
        )

    parts.append(
        f'  <line x1="28" y1="94" x2="872" y2="94" stroke="{t["border"]}" stroke-width="1"/>'
    )

    # Heatmap grid: 53 weeks * 15px pitch = 791.5px; start at x=76 -> ends at 867.5
    grid_x = 76
    grid_y = 118
    cell = 11.5
    step = 15.0

    # Month labels: anchor on the week containing the 1st of a month
    last_mx = -100.0
    for wi, wk in enumerate(weeks):
        days = wk["contributionDays"]
        if not days:
            continue
        first_of_month = next((d for d in days if d["date"].endswith("-01")), None)
        if not first_of_month:
            continue
        dt = datetime.strptime(first_of_month["date"], "%Y-%m-%d")
        mx = grid_x + wi * step
        if (mx - last_mx) >= 34 and mx <= 848:
            parts.append(
                f'  <text x="{mx:.1f}" y="{grid_y - 7}" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="9.5">{dt.strftime("%b")}</text>'
            )
            last_mx = mx

    # Day labels
    for wd, lbl in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        ly = grid_y + wd * step + 9
        parts.append(
            f'  <text x="28" y="{ly:.1f}" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="9.5">{lbl}</text>'
        )

    # Cells
    for wi, wk in enumerate(weeks):
        for d in wk["contributionDays"]:
            wd = d["weekday"]
            cnt = d["contributionCount"]
            lv = level_for(cnt, max_count)
            cx = grid_x + wi * step
            cy = grid_y + wd * step
            parts.append(
                f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{t["levels"][lv]}">'
                f'<title>{d["date"]}: {cnt} contributions</title></rect>'
            )

    # Legend + subtle spectrum bar aligned flush with x=872
    leg_y = 240
    parts.append(
        f'  <rect x="28" y="{leg_y - 4.5}" width="160" height="2" rx="1" fill="url(#aspec)" opacity="0.85"/>'
    )
    parts.append(
        f'  <text x="766" y="{leg_y}" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="9.5">Less</text>'
    )
    for li, color in enumerate(t["levels"]):
        lx = 773 + li * 13
        parts.append(
            f'  <rect x="{lx}" y="{leg_y - 8.5}" width="10" height="10" rx="2" fill="{color}"/>'
        )
    parts.append(
        f'  <text x="872" y="{leg_y}" text-anchor="end" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="9.5">More</text>'
    )

    title = "GitHub Contribution Activity"
    desc = (
        f'{stats["total"]} contributions in the last 12 months ({stats["commits"]} commits, '
        f'{stats["prs"]} pull requests, {stats["current_streak"]}-day current streak, '
        f'{stats["longest_streak"]}-day longest streak) — {mode} mode.'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-labelledby="at ad" fill="none">\n'
        f'  <title id="at">{escape(title)}</title>\n'
        f'  <desc id="ad">{escape(desc)}</desc>\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--login", default="chinmay-dhok")
    parser.add_argument("--input", help="Optional JSON file instead of live gh api call")
    args = parser.parse_args()

    if args.input:
        payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    else:
        payload = fetch_contributions(args.login)

    user = (payload.get("data") or {}).get("user")
    if not user or "contributionsCollection" not in user:
        print("Error: invalid GraphQL response; leaving existing SVGs untouched.", file=sys.stderr)
        return 1

    coll = user["contributionsCollection"]
    cal = coll["contributionCalendar"]
    total = int(cal.get("totalContributions", 0))
    weeks = cal.get("weeks", [])
    days = [d for wk in weeks for d in wk.get("contributionDays", [])]
    if total <= 0 or not days:
        print("Refusing to overwrite SVGs with empty contribution data.", file=sys.stderr)
        return 1

    current_streak, longest_streak = compute_streaks(days)
    active_days = sum(1 for d in days if d.get("contributionCount", 0) > 0)
    stats = {
        "total": total,
        "commits": int(coll.get("totalCommitContributions", 0)),
        "prs": int(coll.get("totalPullRequestContributions", 0)),
        "active_days": active_days,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "weeks": weeks,
        "updated_label": datetime.now(timezone.utc).strftime("%Y-%m-%d UTC"),
    }

    ASSETS.mkdir(parents=True, exist_ok=True)
    for mode, t in THEMES.items():
        (ASSETS / f"activity-{mode}.svg").write_text(
            render_activity(mode, t, stats),
            encoding="utf-8",
        )
    print(f"Updated activity SVGs: {total} contributions, {current_streak}d streak")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
