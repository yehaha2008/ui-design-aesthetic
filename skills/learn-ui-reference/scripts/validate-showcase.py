#!/usr/bin/env python3
"""Static QA gate for interactive motion showcase HTML artifacts.

Enforces anti-patterns A20-A22 and ui-design-aesthetic showcase hygiene:
- At least 1 .template-card with sequential 01..N badge numbers
- Zero <pre> tags (use wrapping parameter badges instead)
- Balanced <script> and <style> tags
- Zero duplicate id="..." attributes
- External https?:// URLs restricted strictly to Tailwind gstatic allowlist
- Both @media (prefers-reduced-motion: reduce) and .sim-reduced fallback present
- Anti-A20: no .innerHTML = '' inside <script> unless explicitly annotated with /* allow-wipe */
- Anti-A21: no large-surface bg-[var(--foreground)] outside explicit allowlist tokens,
  and no trailing spaces inside quoted demo word arrays
"""
from __future__ import annotations

import pathlib
import re
import sys

ALLOWED_URLS = {
    "https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js",
}

ALLOW_FG_BG_HINTS = (
    "cat-btn",
    "w2-sw-thumb",
    "islandPill",
    "bg-[var(--foreground)]', act",
    'bg-[var(--foreground)]", act',
)


def validate_html(path: pathlib.Path) -> list[str]:
    errors: list[str] = []
    s = path.read_text(encoding="utf-8")
    lines = s.splitlines()

    # 1. Cards & sequential badge numbers
    cards = len(re.findall(r'class="template-card\b', s))
    if cards == 0:
        errors.append("No .template-card elements found.")

    badge_nums = [
        int(x)
        for x in re.findall(
            r'<span class="px-2 py-0\.5 rounded-md text-xs [^"]*">(\d\d) · [^<]+</span>',
            s,
        )
    ]
    if badge_nums and badge_nums != list(range(1, cards + 1)):
        errors.append(
            f"Card badge sequence mismatch: expected 01..{cards:02d}, got {badge_nums[:10]}... (len={len(badge_nums)})."
        )

    # 2. No <pre> tags
    pres = len(re.findall(r"<pre\b", s, re.I))
    if pres > 0:
        errors.append(f"Found {pres} <pre> tag(s); use wrapping badge pills instead.")

    # 3. Balanced <script> and <style>
    s_open, s_close = len(re.findall(r"<script\b", s)), len(re.findall(r"</script>", s))
    st_open, st_close = len(re.findall(r"<style\b", s)), len(re.findall(r"</style>", s))
    if s_open != s_close:
        errors.append(f"Unbalanced <script> tags: open={s_open}, close={s_close}.")
    if st_open != st_close:
        errors.append(f"Unbalanced <style> tags: open={st_open}, close={st_close}.")

    # 4. Duplicate element IDs
    ids = re.findall(r'\bid="([^"]+)"', s)
    dups = sorted(set(x for x in ids if ids.count(x) > 1))
    if dups:
        errors.append(f"Duplicate id attribute(s): {dups}.")

    # 5. External URLs allowlist
    urls = sorted(set(re.findall(r'https?://[^\s"\'<>)]+', s)))
    unexpected = [u for u in urls if u not in ALLOWED_URLS]
    if unexpected:
        errors.append(f"Unexpected external URL(s): {unexpected}.")

    # 6. Reduced-motion fallback
    if "prefers-reduced-motion: reduce" not in s:
        errors.append("Missing @media (prefers-reduced-motion: reduce) block.")
    if "sim-reduced" not in s:
        errors.append("Missing body.sim-reduced interactive toggle fallback.")

    # 7. Anti-A20: .innerHTML = '' wipes inside <script>
    in_script = False
    for idx, line in enumerate(lines, 1):
        if "<script" in line and "src=" not in line:
            in_script = True
            continue
        if "</script>" in line:
            in_script = False
            continue
        if in_script and re.search(r"\.innerHTML\s*=\s*(['\"])\1", line):
            if "/* allow-wipe */" not in line:
                errors.append(
                    f"[A20] L{idx}: .innerHTML wipe kills CSS transitions (use persistent DOM or add /* allow-wipe */): {line.strip()[:100]}"
                )

    # 8. Anti-A21: inverted bg-[var(--foreground)] on large tiles
    for idx, line in enumerate(lines, 1):
        if "bg-[var(--foreground)]" in line:
            if not any(h in line for h in ALLOW_FG_BG_HINTS):
                errors.append(
                    f"[A21] L{idx}: suspicious bg-[var(--foreground)] on surface/tile (use var(--card)/var(--content) in dark mode): {line.strip()[:100]}"
                )

    # 9. Anti-A21: trailing spaces in JS quoted string arrays (e.g. 'APPLE! ')
    in_script = False
    for idx, line in enumerate(lines, 1):
        if "<script" in line and "src=" not in line:
            in_script = True
            continue
        if "</script>" in line:
            in_script = False
            continue
        if in_script and re.search(r"\b(?:Words|List|Labels)\s*=\s*\[", line):
            for m in re.finditer(r"(['\"])([^'\"]*?[A-Za-z0-9!?.]\s+)\1", line):
                errors.append(
                    f"[A21] L{idx}: trailing whitespace in demo word {m.group(0)!r}."
                )

    return errors


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: validate-showcase.py <path/to/showcase.html> [--color-check]", file=sys.stderr)
        return 2
    target = pathlib.Path(sys.argv[1])
    run_color = "--color-check" in sys.argv[2:]
    if not target.is_file():
        print(f"File not found: {target}", file=sys.stderr)
        return 2
    errors = validate_html(target)
    if errors:
        print(f"FAIL ({len(errors)} issue(s)) in {target}:")
        for err in errors:
            print(f"  - {err}")
        return 1
    s = target.read_text(encoding="utf-8")
    cards = len(re.findall(r'class="template-card\b', s))
    ids = len(re.findall(r'\bid="([^"]+)"', s))
    print(f"ALL CHECKS PASSED: {target.name} (cards={cards}, ids={ids}, bytes={len(s.encode('utf-8'))})")
    if run_color:
        import subprocess
        ca = pathlib.Path(__file__).resolve().parents[2] / "ui-design-aesthetic" / "scripts" / "color-audit.py"
        if ca.is_file():
            out = subprocess.check_output([sys.executable, str(ca), "scan", str(target)], text=True)
            print("APCA color scan:", out.strip()[:400])
    else:
        print("Tip: pass --color-check (or run color-audit.py) to audit explicit hex contrast pairs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
