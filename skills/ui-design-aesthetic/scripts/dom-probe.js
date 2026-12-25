/**
 * ui-design-aesthetic v2.0.0 — Lightweight Runtime DOM & Layout-Shift Probe
 * Inspired by pbakaus/impeccable (hover_shift.rs) & jakubkrehel/skills (viewport-audit).
 * Zero dependencies. Safe to execute via Chrome DevTools evaluate_script or console.
 */
(function () {
  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const isNarrow = vw < 600;
  const minTarget = isNarrow ? 44 : 32;
  const oddMagic = new Set([13, 15, 17, 19, 21, 23]);
  const broken = [];
  const awkward = [];

  const isVisible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return false;
    const cs = getComputedStyle(el);
    return cs.visibility !== 'hidden' && cs.display !== 'none' && Number(cs.opacity) > 0;
  };

  const labelOf = (el) => {
    const id = el.id ? '#' + el.id : '';
    const txt = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 28);
    return `${el.tagName.toLowerCase()}${id}${txt ? ' "' + txt + '"' : ''}`;
  };

  // 1. Page-level horizontal overflow (Broken)
  if (document.documentElement.scrollWidth > vw + 1) {
    broken.push({
      rule: 'R24',
      type: 'horizontal-overflow',
      detail: `scrollWidth=${document.documentElement.scrollWidth}px > viewport=${vw}px`,
    });
  }

  const isClippedByAncestor = (el) => {
    let p = el.parentElement;
    while (p && p !== document.body && p !== document.documentElement) {
      const ox = getComputedStyle(p).overflowX;
      if (ox === 'hidden' || ox === 'clip' || ox === 'auto' || ox === 'scroll') return true;
      p = p.parentElement;
    }
    return false;
  };

  // 2. Clipped / overflowing elements & text (Broken)
  const allEls = document.querySelectorAll('main *, header *, article *, section *, nav *');
  for (let i = 0; i < allEls.length && broken.length < 40; i++) {
    const el = allEls[i];
    if (!isVisible(el)) continue;
    const r = el.getBoundingClientRect();
    if ((r.right > vw + 2 || r.left < -2) && !isClippedByAncestor(el)) {
      broken.push({ rule: 'R24', type: 'viewport-clip', target: labelOf(el), right: Math.round(r.right), vw });
    }
    const cs = getComputedStyle(el);
    if (
      el.children.length === 0 &&
      el.textContent &&
      el.textContent.trim().length > 0 &&
      cs.overflowX === 'hidden' &&
      cs.textOverflow !== 'ellipsis' &&
      el.scrollWidth > el.clientWidth + 2
    ) {
      awkward.push({ rule: 'R18', type: 'text-clip-no-ellipsis', target: labelOf(el), scrollW: el.scrollWidth, clientW: el.clientWidth });
    }
  }

  // 3. Minimum hit targets (R19)
  const interactiveSel = 'a[href], button, [role="button"], input:not([type="hidden"]), select, textarea, summary';
  const controls = [...document.querySelectorAll(interactiveSel)].filter(isVisible);
  for (const el of controls) {
    const r = el.getBoundingClientRect();
    if (r.width < minTarget - 0.5 || r.height < minTarget - 0.5) {
      awkward.push({
        rule: 'R19',
        type: 'small-hit-target',
        target: labelOf(el),
        size: `${Math.round(r.width)}x${Math.round(r.height)}`,
        min: `${minTarget}x${minTarget}`,
      });
    }
  }

  // 4. 4/8 spacing grid check on containers (R01)
  const containers = [...document.querySelectorAll('main, section, article, header, form, nav, div')].filter(isVisible).slice(0, 180);
  for (const el of containers) {
    const cs = getComputedStyle(el);
    const props = ['paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft', 'rowGap', 'columnGap'];
    for (const p of props) {
      const v = Math.round(parseFloat(cs[p]) || 0);
      if (oddMagic.has(v)) {
        awkward.push({ rule: 'R01', type: 'odd-magic-spacing', target: labelOf(el), prop: p, value: `${v}px` });
        break;
      }
    }
  }

  // 5. Focus layout-shift probe (inspired by impeccable/hover_shift.rs)
  const prevActive = document.activeElement;
  const probeList = controls.slice(0, 40);
  const shifts = [];
  for (const el of probeList) {
    const parent = el.parentElement;
    if (!parent) continue;
    const targets = [el, ...[...parent.children].slice(0, 6)];
    const before = targets.map((t) => ({ r: t.getBoundingClientRect(), tr: getComputedStyle(t).transform }));
    try {
      el.focus({ preventScroll: true });
    } catch (_) {
      continue;
    }
    const after = targets.map((t) => ({ r: t.getBoundingClientRect(), tr: getComputedStyle(t).transform }));
    for (let j = 0; j < targets.length; j++) {
      if (before[j].tr !== after[j].tr) continue; // Ignore pure GPU transform shifts
      const dx = Math.abs(before[j].r.left - after[j].r.left);
      const dy = Math.abs(before[j].r.top - after[j].r.top);
      const dw = Math.abs(before[j].r.width - after[j].r.width);
      const dh = Math.abs(before[j].r.height - after[j].r.height);
      if (Math.max(dx, dy, dw, dh) > 0.5) {
        shifts.push({
          rule: 'M01',
          type: 'focus-layout-shift',
          target: labelOf(el),
          affected: labelOf(targets[j]),
          deltaPx: Number(Math.max(dx, dy, dw, dh).toFixed(2)),
        });
        break;
      }
    }
  }
  try {
    if (prevActive && typeof prevActive.focus === 'function') prevActive.focus({ preventScroll: true });
    else if (document.activeElement && typeof document.activeElement.blur === 'function') document.activeElement.blur();
  } catch (_) {}
  for (const sh of shifts) broken.push(sh);

  const report = {
    viewport: { width: vw, height: vh, tier: vw < 600 ? 'Compact' : vw < 840 ? 'Medium' : vw < 1200 ? 'Expanded' : vw < 1600 ? 'Large' : 'X-Large' },
    broken: broken.slice(0, 30),
    awkward: awkward.slice(0, 40),
    summary: {
      brokenCount: broken.length,
      awkwardCount: awkward.length,
      controlsProbed: probeList.length,
      verdict: broken.length > 0 ? 'FIX_BROKEN' : awkward.length > 5 ? 'POLISH_AWKWARD' : 'PASS',
    },
  };
  window.__uiAestheticProbe = report;
  return report;
})();
