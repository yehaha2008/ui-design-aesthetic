#!/usr/bin/env python3
"""Perceptual color & contrast engine: APCA-W3 (SA98G) + CIE L* Tone + Dislike Fix.

Implements:
- APCA-W3 SA98G (0.0.98G-4g constants) polarity-aware perceptual contrast (Lc)
  Note: APCA is used as a perceptual contrast reference (do NOT claim "WCAG 3 Compliant").
- CIE L* perceptual lightness (HCT Tone 0-100 equivalent): DeltaTone >= 40 (~CR 3.0), >= 50 (~CR 4.5).
- WCAG 2.x relative luminance contrast ratio (for cross-reference).
- DislikeAnalyzer (Palmer & Schloss 2010): flags dark saturated yellow-greens (hue 90-111).
- Dual-theme semantic palette derivation from a single brand seed hex.

Zero third-party dependencies (Python 3.9+ stdlib).
"""
from __future__ import annotations

import argparse
import colorsys
import json
import math
import pathlib
import re
import sys

# ===== APCA-W3 SA98G (G-4g) Constants =====
MAIN_TRC = 2.4
S_RCO = 0.2126729
S_GCO = 0.7151522
S_BCO = 0.0721750

NORM_BG = 0.56
NORM_TXT = 0.57
REV_TXT = 0.62
REV_BG = 0.65

BLK_THRS = 0.022
BLK_CLMP = 1.414
SCALE_BOW = 1.14
SCALE_WOB = 1.14
LO_BOW_OFFSET = 0.027
LO_WOB_OFFSET = 0.027
DELTA_Y_MIN = 0.0005
LO_CLIP = 0.1


def parse_hex(color: str) -> tuple[int, int, int]:
    c = color.strip().lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", c):
        raise ValueError(f"Invalid hex color: {color!r}")
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)


def to_hex(r: int, g: int, b: int) -> str:
    return f"#{max(0, min(255, round(r))):02X}{max(0, min(255, round(g))):02X}{max(0, min(255, round(b))):02X}"


def srgb_to_y(r: int, g: int, b: int) -> float:
    return (
        S_RCO * ((r / 255.0) ** MAIN_TRC)
        + S_GCO * ((g / 255.0) ** MAIN_TRC)
        + S_BCO * ((b / 255.0) ** MAIN_TRC)
    )


def apca_contrast(txt_hex: str, bg_hex: str) -> float:
    """Return signed APCA Lc contrast (+ for dark text on light bg, - for light on dark)."""
    txt_y = srgb_to_y(*parse_hex(txt_hex))
    bg_y = srgb_to_y(*parse_hex(bg_hex))

    if txt_y <= BLK_THRS:
        txt_y += (BLK_THRS - txt_y) ** BLK_CLMP
    if bg_y <= BLK_THRS:
        bg_y += (BLK_THRS - bg_y) ** BLK_CLMP

    if abs(bg_y - txt_y) < DELTA_Y_MIN:
        return 0.0

    if bg_y > txt_y:  # BoW (positive)
        sapc = ((bg_y ** NORM_BG) - (txt_y ** NORM_TXT)) * SCALE_BOW
        out = 0.0 if sapc < LO_CLIP else sapc - LO_BOW_OFFSET
    else:  # WoB (negative)
        sapc = ((bg_y ** REV_BG) - (txt_y ** REV_TXT)) * SCALE_WOB
        out = 0.0 if sapc > -LO_CLIP else sapc + LO_WOB_OFFSET

    return out * 100.0


def _srgb_linear_wcag(c_255: int) -> float:
    s = c_255 / 255.0
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def wcag_luminance(hex_color: str) -> float:
    r, g, b = parse_hex(hex_color)
    return 0.2126 * _srgb_linear_wcag(r) + 0.7152 * _srgb_linear_wcag(g) + 0.0722 * _srgb_linear_wcag(b)


def wcag_contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = wcag_luminance(fg_hex)
    l2 = wcag_luminance(bg_hex)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def tone_lstar(hex_color: str) -> float:
    """CIE L* perceptual lightness (0-100, equivalent to HCT Tone)."""
    y = wcag_luminance(hex_color)
    e = 216.0 / 24389.0
    k = 24389.0 / 27.0
    return (y * k) if y <= e else (116.0 * (y ** (1.0 / 3.0)) - 16.0)


def hex_to_hsl(hex_color: str) -> tuple[float, float, float]:
    r, g, b = parse_hex(hex_color)
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    return h * 360.0, s, l


def hsl_to_hex(h_deg: float, s: float, l: float) -> str:
    h = (h_deg % 360.0) / 360.0
    s = max(0.0, min(1.0, s))
    l = max(0.0, min(1.0, l))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return to_hex(r * 255.0, g * 255.0, b * 255.0)


def color_at_tone(h_deg: float, sat: float, target_tone: float) -> str:
    """Binary-search HSL lightness to hit a target CIE L* Tone while preserving hue."""
    lo, hi = 0.0, 1.0
    best = hsl_to_hex(h_deg, sat, 0.5)
    for _ in range(20):
        mid = (lo + hi) / 2.0
        cand = hsl_to_hex(h_deg, sat, mid)
        t = tone_lstar(cand)
        best = cand
        if t < target_tone:
            lo = mid
        else:
            hi = mid
    return best


def is_disliked(hex_color: str) -> bool:
    """Flag universally disliked dark saturated yellow-greens (Palmer & Schloss 2010).

    Note: Google HCT/CAM16 hue 90-111° maps approximately to HSL hue 55-95° in sRGB.
    """
    h, s, _ = hex_to_hsl(hex_color)
    t = tone_lstar(hex_color)
    return (55.0 <= round(h) <= 95.0) and (s > 0.18) and (t < 65.0)


def fix_if_disliked(hex_color: str) -> str:
    if not is_disliked(hex_color):
        return hex_color
    h, s, _ = hex_to_hsl(hex_color)
    return color_at_tone(h, min(s, 0.55), 70.0)


def apca_grade(abs_lc: float, size: float = 14.0, weight: int = 400) -> dict:
    if size >= 24 and weight >= 500 or size >= 32:
        min_lc, tier = 45.0, "large-headline"
    elif size >= 18 or weight >= 600:
        min_lc, tier = 60.0, "ui-subhead"
    else:
        min_lc, tier = 75.0, "body-text"
    return {
        "tier": tier,
        "recommendedMinLc": min_lc,
        "passes": abs_lc >= min_lc,
        "nonTextPass": abs_lc >= 30.0,
    }


def check_pair(fg: str, bg: str, size: float = 14.0, weight: int = 400) -> dict:
    lc = apca_contrast(fg, bg)
    cr = wcag_contrast_ratio(fg, bg)
    tf, tb = tone_lstar(fg), tone_lstar(bg)
    dt = abs(tf - tb)
    grade = apca_grade(abs(lc), size=size, weight=weight)
    return {
        "fg": fg.upper(),
        "bg": bg.upper(),
        "apcaLc": round(lc, 1),
        "polarity": "BoW (浅底深字)" if lc > 0 else ("WoB (深底浅字)" if lc < 0 else "flat"),
        "wcag2Ratio": round(cr, 2),
        "toneFg": round(tf, 1),
        "toneBg": round(tb, 1),
        "deltaTone": round(dt, 1),
        "toneGuarantee": ">=4.5 CR" if dt >= 50 else (">=3.0 CR" if dt >= 40 else "<3.0 CR"),
        "assessment": grade,
        "fgDisliked": is_disliked(fg),
        "bgDisliked": is_disliked(bg),
        "note": "APCA Lc perceptual contrast reference (not an official WCAG 3 compliance claim).",
    }


def derive_palette(seed_hex: str) -> dict:
    fixed_seed = fix_if_disliked(seed_hex.upper())
    h, s, _ = hex_to_hsl(fixed_seed)
    neutral_s = min(0.08, s * 0.16)
    accent_s = min(0.82, max(0.45, s))

    light = {
        "--background": color_at_tone(h, neutral_s, 98.5),
        "--card": color_at_tone(h, neutral_s * 0.5, 100.0),
        "--content": color_at_tone(h, neutral_s, 94.5),
        "--border": color_at_tone(h, neutral_s, 86.0),
        "--foreground": color_at_tone(h, neutral_s, 14.0),
        "--muted-foreground": color_at_tone(h, neutral_s, 42.0),
        "--primary": color_at_tone(h, accent_s, 46.0),
        "--primary-foreground": "#FFFFFF",
    }
    dark = {
        "--background": color_at_tone(h, neutral_s, 8.0),
        "--card": color_at_tone(h, neutral_s, 12.5),
        "--content": color_at_tone(h, neutral_s, 18.0),
        "--border": color_at_tone(h, neutral_s, 27.0),
        "--foreground": color_at_tone(h, neutral_s, 94.0),
        "--muted-foreground": color_at_tone(h, neutral_s, 68.0),
        "--primary": color_at_tone(h, min(0.88, accent_s), 52.0),
        "--primary-foreground": "#FFFFFF",
    }
    # Ensure primary button text passes high APCA Lc
    for pal in (light, dark):
        if abs(apca_contrast(pal["--primary-foreground"], pal["--primary"])) < 60:
            w = abs(apca_contrast("#FFFFFF", pal["--primary"]))
            k = abs(apca_contrast("#0B0F19", pal["--primary"]))
            pal["--primary-foreground"] = "#FFFFFF" if w >= k else "#0B0F19"

    return {
        "inputSeed": seed_hex.upper(),
        "effectiveSeed": fixed_seed,
        "dislikeAdjusted": fixed_seed != seed_hex.upper(),
        "light": light,
        "dark": dark,
        "checks": {
            "lightBody": check_pair(light["--foreground"], light["--background"]),
            "lightPrimary": check_pair(light["--primary-foreground"], light["--primary"], size=14, weight=600),
            "darkBody": check_pair(dark["--foreground"], dark["--background"]),
            "darkPrimary": check_pair(dark["--primary-foreground"], dark["--primary"], size=14, weight=600),
        },
    }


def scan_file(path: pathlib.Path) -> list[dict]:
    """Scan CSS/HTML blocks for explicit hex color + background declarations."""
    txt = path.read_text(encoding="utf-8")
    findings: list[dict] = []
    for m in re.finditer(r"\{([^{}]+)\}", txt):
        block = m.group(1)
        fg_m = re.search(r"(?<![a-z-])color\s*:\s*(#[0-9a-fA-F]{3,6})\b", block)
        bg_m = re.search(r"background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,6})\b", block)
        if fg_m and bg_m:
            findings.append(check_pair(fg_m.group(1), bg_m.group(1)))
    return findings


def run_self_test() -> int:
    lc_bw = apca_contrast("#000000", "#FFFFFF")
    lc_wb = apca_contrast("#FFFFFF", "#000000")
    lc_mid = apca_contrast("#888888", "#FFFFFF")
    assert 105.0 <= lc_bw <= 107.0, f"Unexpected BoW Lc: {lc_bw}"
    assert -109.0 <= lc_wb <= -107.0, f"Unexpected WoB Lc: {lc_wb}"
    assert 61.0 <= lc_mid <= 65.0, f"Unexpected #888 on #fff Lc: {lc_mid}"
    assert abs(tone_lstar("#000000") - 0.0) < 0.1
    assert abs(tone_lstar("#FFFFFF") - 100.0) < 0.1
    assert is_disliked("#5A6018") is True
    assert is_disliked("#2563EB") is False
    fixed = fix_if_disliked("#5A6018")
    assert is_disliked(fixed) is False, f"Dislike fix failed: {fixed}"
    pal = derive_palette("#2563EB")
    assert abs(pal["checks"]["lightBody"]["apcaLc"]) >= 75
    assert abs(pal["checks"]["darkBody"]["apcaLc"]) >= 75
    print(
        f"SELF-TEST PASSED: BoW={lc_bw:.1f} WoB={lc_wb:.1f} Mid={lc_mid:.1f} "
        f"dislike_fix=#5A6018->{fixed} lightBodyLc={pal['checks']['lightBody']['apcaLc']} "
        f"darkBodyLc={pal['checks']['darkBody']['apcaLc']}"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="APCA-W3 & HCT Color Audit Engine")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check", help="Check foreground/background contrast")
    p_chk.add_argument("fg")
    p_chk.add_argument("bg")
    p_chk.add_argument("--size", type=float, default=14.0)
    p_chk.add_argument("--weight", type=int, default=400)

    p_drv = sub.add_parser("derive", help="Derive light/dark semantic palette from seed hex")
    p_drv.add_argument("seed")
    p_drv.add_argument("--format", choices=["css", "json"], default="css")

    p_scn = sub.add_parser("scan", help="Scan HTML/CSS file for explicit hex fg/bg pairs")
    p_scn.add_argument("file")

    sub.add_parser("self-test", help="Run built-in APCA/HCT/Dislike assertions")

    args = parser.parse_args()
    if args.cmd == "self-test":
        return run_self_test()
    if args.cmd == "check":
        print(json.dumps(check_pair(args.fg, args.bg, args.size, args.weight), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "derive":
        res = derive_palette(args.seed)
        if args.format == "json":
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            lines = [
                f"/* Derived from {res['inputSeed']} (effective: {res['effectiveSeed']}, adjusted: {res['dislikeAdjusted']}) */",
                "/* APCA Lc perceptual contrast reference */",
                ":root {",
            ]
            for k, v in res["light"].items():
                lines.append(f"  {k}: {v};")
            lines.append("}")
            lines.append('@media (prefers-color-scheme: dark) { :root {')
            for k, v in res["dark"].items():
                lines.append(f"  {k}: {v};")
            lines.append("} }")
            lines.append(
                f"/* Checks: lightBody Lc={res['checks']['lightBody']['apcaLc']} | "
                f"lightPrimary Lc={res['checks']['lightPrimary']['apcaLc']} | "
                f"darkBody Lc={res['checks']['darkBody']['apcaLc']} | "
                f"darkPrimary Lc={res['checks']['darkPrimary']['apcaLc']} */"
            )
            print("\n".join(lines))
        return 0
    if args.cmd == "scan":
        findings = scan_file(pathlib.Path(args.file))
        fails = [f for f in findings if not f["assessment"]["passes"]]
        print(json.dumps({"totalPairs": len(findings), "belowRecommended": len(fails), "findings": findings}, ensure_ascii=False, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
