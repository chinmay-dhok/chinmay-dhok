#!/usr/bin/env python3
"""Hygiene & a11y checks for chinmay-dhok/README.md and self-hosted SVGs."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"

FORBIDDEN_HOSTS = (
    "capsule-render.vercel.app",
    "github-readme-streak-stats.herokuapp.com",
    "github-readme-stats.vercel.app",
    "img.shields.io",
)


def main() -> int:
    errors: list[str] = []
    md = README.read_text(encoding="utf-8")

    # 1. No third-party image widgets/beacons
    for host in FORBIDDEN_HOSTS:
        if host in md:
            errors.append(f"Forbidden external widget host in README.md: {host}")

    # 2. Every <img ...> must have non-empty alt and local src existing on disk
    for match in re.finditer(r"<img\b([^>]*)>", md, re.IGNORECASE | re.DOTALL):
        attrs = match.group(1)
        alt_m = re.search(r'\balt="([^"]*)"', attrs)
        if not alt_m or not alt_m.group(1).strip():
            errors.append(f"<img> missing non-empty alt attribute: {match.group(0)[:100]}")
        src_m = re.search(r'\bsrc="([^"]+)"', attrs)
        if src_m:
            src = src_m.group(1)
            if src.startswith("http://") or src.startswith("https://"):
                errors.append(f"External <img> src disallowed (self-host in assets/): {src}")
            else:
                target = (ROOT / src.lstrip("./")).resolve()
                if not target.is_file():
                    errors.append(f"Missing local image asset: {src}")

    # 3. Every <source srcset="..."> must exist locally
    for match in re.finditer(r'\bsrcset="([^"]+)"', md, re.IGNORECASE):
        src = match.group(1)
        if src.startswith("http://") or src.startswith("https://"):
            errors.append(f"External <source> srcset disallowed: {src}")
        else:
            target = (ROOT / src.lstrip("./")).resolve()
            if not target.is_file():
                errors.append(f"Missing local srcset asset: {src}")

    # 4. Validate all SVGs in assets/
    svgs = sorted(ASSETS.glob("*.svg"))
    if not svgs:
        errors.append("No SVG files found in assets/")
    for svg in svgs:
        raw = svg.read_text(encoding="utf-8")
        lower = raw.lower()
        for bad in ("<script", "onload=", "onclick=", "onerror=", "http://", "https://"):
            # Allow standard xmlns attribute only
            if bad == "http://" and raw.count("http://") == raw.count("http://www.w3.org/2000/svg"):
                continue
            if bad in lower:
                errors.append(f"{svg.name}: contains disallowed token '{bad}'")
        try:
            tree = ET.fromstring(raw)
        except ET.ParseError as exc:
            errors.append(f"{svg.name}: XML parse error: {exc}")
            continue
        has_title = any(el.tag.endswith("title") and (el.text or "").strip() for el in tree.iter())
        if not has_title:
            errors.append(f"{svg.name}: missing <title> element for accessibility")

    if errors:
        print("Hygiene check FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"Hygiene check PASSED ({len(svgs)} SVGs validated, zero external image beacons).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
