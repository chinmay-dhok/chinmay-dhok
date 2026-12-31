#!/usr/bin/env python3
"""Generate self-hosted, dual-theme (dark/light) v3.1 SVGs for chinmay-dhok/README.md.

Design system: Chinmay Dhok Ecosystem DESIGN.md v3.1 (Architectural Obsidian & Alabaster)
Zero external hosts, zero inline scripts, WCAG 2.2 AA contrast, <title>/<desc> on every SVG.
"""

from __future__ import annotations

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
        "bg_band": "#111317",
        "surface": "#15181d",
        "surface_var": "#1b1f25",
        "text": "#f2f3f5",
        "text_sec": "#a3a9b2",
        "muted": "#8e96a3",
        "border": "rgba(255,255,255,0.10)",
        "border_strong": "rgba(255,255,255,0.18)",
        "primary": "#8ab4f8",
        "accent_solid": "#0b57d0",
        "accent_ink": "#ffffff",
        "c_cloud": "#8ab4f8",
        "c_app": "#f28b82",
        "c_code": "#81c995",
        "c_grc": "#fdd663",
        "glow_a": "#4285f4",
        "glow_a_op": "0.14",
        "glow_b": "#8b3fe6",
        "glow_b_op": "0.09",
        "ring_stroke": "rgba(138,180,248,0.14)",
        "bar_dim": "rgba(255,255,255,0.16)",
        "bar_dim_2": "rgba(255,255,255,0.10)",
        "shield_outer_1": "#1e2940",
        "shield_outer_2": "#131622",
        "shield_outer_3": "#0b0d14",
        "shield_bg": "#0d1018",
        "shield_inner_stroke": "rgba(255,255,255,0.12)",
    },
    "light": {
        "bg": "#f8f9fb",
        "bg_band": "#f4f5f6",
        "surface": "#ffffff",
        "surface_var": "#eceff4",
        "text": "#1e1e1e",
        "text_sec": "#595e66",
        "muted": "#586475",
        "border": "rgba(0,0,0,0.10)",
        "border_strong": "rgba(0,0,0,0.18)",
        "primary": "#0b57d0",
        "accent_solid": "#0b57d0",
        "accent_ink": "#ffffff",
        "c_cloud": "#0b57d0",
        "c_app": "#c5221f",
        "c_code": "#137333",
        "c_grc": "#945200",
        "glow_a": "#4285f4",
        "glow_a_op": "0.07",
        "glow_b": "#8b3fe6",
        "glow_b_op": "0.04",
        "ring_stroke": "rgba(11,87,208,0.14)",
        "bar_dim": "rgba(0,0,0,0.14)",
        "bar_dim_2": "rgba(0,0,0,0.08)",
        "shield_outer_1": "#1e2940",
        "shield_outer_2": "#131622",
        "shield_outer_3": "#0b0d14",
        "shield_bg": "#0f172a",
        "shield_inner_stroke": "rgba(255,255,255,0.18)",
    },
}


def spectrum_defs(grad_id: str) -> str:
    return (
        f'<linearGradient id="{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">'
        '<stop offset="0%" stop-color="#ea4335"/>'
        '<stop offset="30%" stop-color="#d93b7a"/>'
        '<stop offset="64%" stop-color="#8b3fe6"/>'
        '<stop offset="100%" stop-color="#4285f4"/>'
        "</linearGradient>"
    )


def svg_wrap(w: int, h: int, title: str, desc: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-labelledby="t d" fill="none">\n'
        f'  <title id="t">{escape(title)}</title>\n'
        f'  <desc id="d">{escape(desc)}</desc>\n'
        f"{body}\n"
        "</svg>\n"
    )


def render_hero(mode: str, t: dict[str, str]) -> str:
    body = f"""  <defs>
    {spectrum_defs("spec")}
    <radialGradient id="ga" cx="84%" cy="32%" r="42%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="{t['glow_a_op']}"/>
      <stop offset="60%" stop-color="{t['glow_b']}" stop-opacity="{t['glow_b_op']}"/>
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rim" x1="10" y1="8" x2="54" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#4285f4"/>
      <stop offset="52%" stop-color="#8b3fe6"/>
      <stop offset="100%" stop-color="#d93b7a"/>
    </linearGradient>
    <linearGradient id="glass" x1="14" y1="10" x2="50" y2="54" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['shield_outer_1']}" stop-opacity="0.96"/>
      <stop offset="50%" stop-color="{t['shield_outer_2']}" stop-opacity="0.98"/>
      <stop offset="100%" stop-color="{t['shield_outer_3']}" stop-opacity="1"/>
    </linearGradient>
    <linearGradient id="spark" x1="24" y1="20" x2="40" y2="42" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#93c5fd"/>
      <stop offset="55%" stop-color="#c4b5fd"/>
      <stop offset="100%" stop-color="#f9a8d4"/>
    </linearGradient>
    <clipPath id="cardClip"><rect x="0.5" y="0.5" width="899" height="213" rx="24"/></clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect x="0.5" y="0.5" width="899" height="213" rx="24" fill="{t['bg']}"/>
    <rect x="0.5" y="0.5" width="899" height="213" rx="24" fill="url(#ga)"/>

    <!-- Subtle radar orbital hairlines echoing chinmaydhok.com -->
    <circle cx="776" cy="105" r="118" stroke="{t['ring_stroke']}" stroke-width="1" stroke-dasharray="3 6"/>
    <circle cx="776" cy="105" r="82" stroke="{t['ring_stroke']}" stroke-width="1"/>
    <circle cx="776" cy="105" r="56" stroke="{t['border']}" stroke-width="1"/>

    <!-- Orbital pillar nodes -->
    <circle cx="718" cy="46" r="4" fill="{t['c_cloud']}"/>
    <circle cx="852" cy="84" r="3.5" fill="{t['c_app']}"/>
    <circle cx="820" cy="176" r="3.5" fill="{t['c_code']}"/>
    <circle cx="696" cy="126" r="3" fill="{t['c_grc']}"/>

    <!-- Shield-spark brand emblem from icons/logo.svg -->
    <g transform="translate(734, 63) scale(1.3125)">
      <rect width="64" height="64" rx="16" fill="{t['shield_bg']}"/>
      <path d="M32 10L50 17.5V31.5C50 42.8 42.2 50.6 32 54C21.8 50.6 14 42.8 14 31.5V17.5L32 10Z" fill="url(#glass)" stroke="url(#rim)" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M32 15.5L44.5 20.8V31.1C44.5 39.2 38.9 44.9 32 47.7C25.1 44.9 19.5 39.2 19.5 31.1V20.8L32 15.5Z" stroke="{t['shield_inner_stroke']}" stroke-width="1"/>
      <path d="M32 20.5L35.2 28.2L43 31.4L35.2 34.6L32 42.3L28.8 34.6L21 31.4L28.8 28.2L32 20.5Z" fill="url(#spark)"/>
    </g>

    <!-- Monospace eyebrow kicker -->
    <circle cx="44" cy="48" r="3.5" fill="{t['c_code']}"/>
    <text x="56" y="52" fill="{t['primary']}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="1.4">SENIOR INFORMATION SECURITY ANALYST · INDIA</text>

    <!-- Primary Display Name -->
    <text x="42" y="110" fill="{t['text']}" font-family="{FONT_SANS}" font-size="48" font-weight="700" letter-spacing="-1.4">Chinmay Dhok</text>

    <!-- 1-Line Positioning -->
    <text x="44" y="142" fill="{t['text_sec']}" font-family="{FONT_SANS}" font-size="16.5" font-weight="500">CloudSec · AppSec · CodeSec · GRC &amp; Privacy · Hands-On AI Builder</text>

    <!-- Quiet micro-meta strip -->
    <text x="44" y="172" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="12" letter-spacing="0.3">GCP · AZURE · AWS   /   ISO 27001 &amp; SOC 2   /   ZERO-TRUST &amp; AI SECOPS</text>

    <!-- Signature 2px 4-stop spectrum rule -->
    <rect x="42" y="198" width="816" height="2.5" rx="1.25" fill="url(#spec)"/>
  </g>
  <rect x="0.5" y="0.5" width="899" height="213" rx="24" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(
        900,
        214,
        "Chinmay Dhok — Senior Information Security Analyst",
        f"Architectural {mode}-mode hero banner for Chinmay Dhok covering CloudSec, AppSec, CodeSec, GRC, Privacy, and AI SecOps.",
        body,
    )


def render_ledger(mode: str, t: dict[str, str]) -> str:
    cols = [
        ("EXPERIENCE", "6+ yrs", "GCP · Azure · AWS", None),
        ("COMPLIANCE", "ISO & SOC 2", "27001:2022 · Type II · DPDPA", None),
        ("CREDENTIALS", "22 + 8", "Google Diamond · ISC2 · MS", None),
        ("LIVE ECOSYSTEM", "8 / 8 Up", "24/7 telemetry · strict CSP", t["c_code"]),
    ]
    parts = [
        f'  <rect x="0.5" y="0.5" width="899" height="105" rx="20" fill="{t["bg_band"]}" stroke="{t["border"]}" stroke-width="1"/>'
    ]
    col_w = 900 / 4
    for i, (kicker, stat, sub, dot) in enumerate(cols):
        x = i * col_w
        if i > 0:
            parts.append(
                f'  <line x1="{x:.1f}" y1="22" x2="{x:.1f}" y2="84" stroke="{t["border"]}" stroke-width="1"/>'
            )
        tx = x + 28
        parts.append(
            f'  <text x="{tx:.1f}" y="35" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.2">{escape(kicker)}</text>'
        )
        if dot:
            parts.append(f'  <circle cx="{tx + 5:.1f}" cy="58" r="4.5" fill="{dot}"/>')
            stat_x = tx + 17
        else:
            stat_x = tx
        parts.append(
            f'  <text x="{stat_x:.1f}" y="66" fill="{t["text"]}" font-family="{FONT_SANS}" font-size="24" font-weight="700" letter-spacing="-0.6">{escape(stat)}</text>'
        )
        parts.append(
            f'  <text x="{tx:.1f}" y="86" fill="{t["text_sec"]}" font-family="{FONT_SANS}" font-size="12">{escape(sub)}</text>'
        )
    return svg_wrap(
        900,
        106,
        "Quick-Facts Career Ledger",
        f"Four-column {mode}-mode summary: 6+ years experience, ISO 27001 and SOC 2 compliance, 22 Google badges plus 8 Microsoft certs, and 8 of 8 ecosystem endpoints operational.",
        "\n".join(parts),
    )


def render_pillars(mode: str, t: dict[str, str]) -> str:
    pillars = [
        (
            "01 · CLOUDSEC",
            "Cloud & Zero-Trust",
            t["c_cloud"],
            ["GCP PAM JIT · SCC · WIF", "VPC-SC · Cloud Armor", "Azure Entra · AWS IAM", "Terraform · Tailscale"],
        ),
        (
            "02 · APPSEC",
            "VAPT & App Security",
            t["c_app"],
            ["Web · Mobile SDK · API", "Cookie & CMP Audits", "Burp Suite · Nuclei", "Contextual CVSS v3.1"],
        ),
        (
            "03 · CODESEC",
            "Supply Chain & CI",
            t["c_code"],
            ["GitHub Actions SCA", "Branch Rulesets · Semver", "Gitleaks · Trivy · Semgrep", "DMARC p=reject · BIMI"],
        ),
        (
            "04 · GRC & AI",
            "Privacy & AI SecOps",
            t["c_grc"],
            ["ISO 27001 · SOC 2 Type II", "GDPR · CCPA · DPDPA", "Gemini & Claude Agents", "MCP & AI CLI Isolation"],
        ),
    ]
    gap = 14
    cw = (900 - gap * 3) / 4  # 214.5
    parts = []
    for i, (code, title, accent, items) in enumerate(pillars):
        x = i * (cw + gap)
        cid = f"pc{i}"
        parts.append(
            f'  <defs><clipPath id="{cid}"><rect x="{x + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="199" rx="18"/></clipPath></defs>'
        )
        parts.append(f'  <g clip-path="url(#{cid})">')
        parts.append(
            f'    <rect x="{x + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="199" rx="18" fill="{t["surface"]}"/>'
        )
        parts.append(
            f'    <rect x="{x:.1f}" y="0" width="{cw:.1f}" height="3" fill="{accent}"/>'
        )
        tx = x + 18
        parts.append(
            f'    <circle cx="{tx + 4:.1f}" cy="28" r="3.5" fill="{accent}"/>'
        )
        parts.append(
            f'    <text x="{tx + 14:.1f}" y="32" fill="{accent}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">{escape(code)}</text>'
        )
        parts.append(
            f'    <text x="{tx:.1f}" y="60" fill="{t["text"]}" font-family="{FONT_SANS}" font-size="15.5" font-weight="700" letter-spacing="-0.3">{escape(title)}</text>'
        )
        parts.append(
            f'    <line x1="{tx:.1f}" y1="74" x2="{x + cw - 18:.1f}" y2="74" stroke="{t["border"]}" stroke-width="1"/>'
        )
        for j, item in enumerate(items):
            y = 100 + j * 24
            parts.append(
                f'    <text x="{tx:.1f}" y="{y}" fill="{t["text_sec"]}" font-family="{FONT_SANS}" font-size="12.5">{escape(item)}</text>'
            )
        parts.append("  </g>")
        parts.append(
            f'  <rect x="{x + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="199" rx="18" stroke="{t["border"]}" stroke-width="1"/>'
        )
    return svg_wrap(
        900,
        200,
        "Four-Pillar Security Architecture",
        f"Four-column {mode}-mode grid detailing CloudSec, AppSec, CodeSec, and GRC & AI capabilities.",
        "\n".join(parts),
    )


def render_button(
    slug: str,
    label: str,
    width: int,
    primary: bool,
    icon_paths: str,
    mode: str,
    t: dict[str, str],
) -> str:
    if primary:
        fill = t["accent_solid"]
        stroke = t["accent_solid"]
        ink = t["accent_ink"]
        icon_ink = t["accent_ink"]
    else:
        fill = t["surface"]
        stroke = t["border_strong"]
        ink = t["text"]
        icon_ink = t["primary"] if slug == "status" else t["text_sec"]
    if slug == "status" and not primary:
        icon_ink = t["c_code"]
    elif slug == "cyber-safety" and not primary:
        icon_ink = t["c_cloud"]

    body = (
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="35" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="1"/>\n'
        f'  <g transform="translate(15, 10)" stroke="{icon_ink}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" fill="none">{icon_paths}</g>\n'
        f'  <text x="38" y="22.5" fill="{ink}" font-family="{FONT_SANS}" font-size="12.5" font-weight="600">{escape(label)}</text>'
    )
    return svg_wrap(width, 36, label, f"{label} ({mode} mode button)", body)


def render_spotlight_card(
    slug: str,
    kicker_left: str,
    kicker_right: str,
    status_label: str,
    status_color: str,
    chips: list[str],
    title: str,
    desc_line1: str,
    desc_line2: str,
    cta: str,
    mode: str,
    t: dict[str, str],
) -> str:
    w, h = 290, 232
    # Mini editorial wireframe preview mirroring portfolio.css .sw-preview
    chip_w = 76
    chip_gap = 7
    chip_start = 24
    chips_svg = []
    for idx, ch in enumerate(chips):
        cx = chip_start + idx * (chip_w + chip_gap)
        chips_svg.append(
            f'    <rect x="{cx}" y="68" width="{chip_w}" height="22" rx="6" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>'
        )
        chips_svg.append(
            f'    <text x="{cx + chip_w / 2:.1f}" y="82.5" text-anchor="middle" fill="{t["text_sec"]}" font-family="{FONT_MONO}" font-size="9.5" font-weight="500">{escape(ch)}</text>'
        )

    body = f"""  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
  <!-- Editorial wireframe preview -->
  <rect x="14" y="14" width="{w - 28}" height="86" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="26" y="32" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9">{escape(kicker_left)}</text>
  <text x="{w - 26}" y="32" text-anchor="end" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="9.5" font-weight="600">{escape(kicker_right)}</text>
  <rect x="26" y="42" width="168" height="5.5" rx="2.75" fill="{t['bar_dim']}"/>
  <rect x="26" y="53" width="122" height="5.5" rx="2.75" fill="{t['bar_dim_2']}"/>
{chr(10).join(chips_svg)}

  <!-- Card metadata -->
  <circle cx="20" cy="121" r="3.5" fill="{status_color}"/>
  <text x="30" y="124.5" fill="{t['muted']}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8">{escape(status_label)}</text>
  <text x="16" y="150" fill="{t['text']}" font-family="{FONT_SANS}" font-size="17" font-weight="700" letter-spacing="-0.3">{escape(title)}</text>
  <text x="16" y="172" fill="{t['text_sec']}" font-family="{FONT_SANS}" font-size="12.5">{escape(desc_line1)}</text>
  <text x="16" y="189" fill="{t['text_sec']}" font-family="{FONT_SANS}" font-size="12.5">{escape(desc_line2)}</text>

  <!-- Direct link cue -->
  <line x1="16" y1="201" x2="{w - 16}" y2="201" stroke="{t['border']}" stroke-width="1"/>
  <text x="16" y="219" fill="{t['primary']}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{escape(cta)}</text>"""
    return svg_wrap(w, h, title, f"{title} — {desc_line1} {desc_line2} ({mode} mode card)", body)


def render_divider(mode: str) -> str:
    body = (
        f"  <defs>{spectrum_defs('fspec')}</defs>\n"
        '  <rect x="180" y="5" width="540" height="2" rx="1" fill="url(#fspec)" opacity="0.85"/>'
    )
    return svg_wrap(900, 12, "Section divider", f"Spectrum hairline divider ({mode} mode)", body)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    buttons = [
        (
            "portfolio",
            "chinmaydhok.com",
            160,
            True,
            '<circle cx="8" cy="8" r="6"/><path d="M2 8h12M8 2a9 9 0 0 1 0 12M8 2a9 9 0 0 0 0 12"/>',
        ),
        (
            "cyber-safety",
            "Cyber Safety Check",
            170,
            False,
            '<path d="M8 1.8 13 4v4.1c0 3.3-2.2 5.6-5 6.4-2.8-.8-5-3.1-5-6.4V4l5-2.2Z"/><path d="m5.8 8.2 1.5 1.5 3-3.1"/>',
        ),
        (
            "status",
            "Live Status · 8/8",
            154,
            False,
            '<path d="M1.5 8h2.6l1.7-4 2.4 8 1.9-5 1.3 1h3.1"/>',
        ),
        (
            "skills",
            "Google Skills",
            134,
            False,
            '<path d="M8 2 14 5.3 8 8.6 2 5.3 8 2Z"/><path d="M4.2 6.8v3.6c0 1.2 1.7 2.2 3.8 2.2s3.8-1 3.8-2.2V6.8"/>',
        ),
        (
            "linkedin",
            "LinkedIn",
            106,
            False,
            '<rect x="2" y="2" width="12" height="12" rx="2.5"/><path d="M5.2 6.8v4.2M5.2 4.8v.1M8.1 11V6.8M8.1 8.4c0-1 .8-1.6 1.7-1.6s1.5.7 1.5 1.8V11"/>',
        ),
        (
            "email",
            "Email",
            88,
            False,
            '<rect x="1.8" y="3.3" width="12.4" height="9.4" rx="2"/><path d="m2.4 4.2 5.6 4.4 5.6-4.4"/>',
        ),
    ]

    for mode, t in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(render_hero(mode, t), encoding="utf-8")
        (ASSETS / f"ledger-{mode}.svg").write_text(render_ledger(mode, t), encoding="utf-8")
        (ASSETS / f"pillars-{mode}.svg").write_text(render_pillars(mode, t), encoding="utf-8")
        (ASSETS / f"divider-{mode}.svg").write_text(render_divider(mode), encoding="utf-8")

        for slug, label, width, primary, icon_paths in buttons:
            (ASSETS / f"btn-{slug}-{mode}.svg").write_text(
                render_button(slug, label, width, primary, icon_paths, mode, t),
                encoding="utf-8",
            )

        cards = [
            (
                "portfolio",
                "CHINMAYDHOK.COM",
                "V3.1",
                "LIVE · PUBLIC",
                t["c_code"],
                ["Strict CSP", "SecBot", "Workers"],
                "Security Portfolio",
                "Flagship M3 console with 4-pillar",
                "radar, Job Prep & live KEV SecBot.",
                "Open chinmaydhok.com  ↗",
            ),
            (
                "cyber-safety",
                "CYBER SAFETY",
                "EN/MR/HI",
                "NEW · FREE GUIDE",
                t["c_cloud"],
                ["90s Quiz", "Scam Check", "Cards"],
                "Cyber Safety Check",
                "Privacy-first family check: guided",
                "quiz, Spot-the-Scam & flashcards.",
                "Try free 90s check  ↗",
            ),
            (
                "status",
                "STATUS MONITOR",
                "15 MIN",
                "24/7 · 8/8 UP",
                t["c_code"],
                ["Python", "Actions", "Orphan"],
                "Live Status Monitor",
                "Automated uptime & latency probes",
                "on an isolated status-data branch.",
                "View live telemetry  ↗",
            ),
        ]
        for args in cards:
            slug = args[0]
            (ASSETS / f"spotlight-{slug}-{mode}.svg").write_text(
                render_spotlight_card(*args, mode, t),
                encoding="utf-8",
            )

    print(f"Generated brand SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
