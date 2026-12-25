# UI Design & Layout Aesthetic Rules

Whenever a task involves UI/UX design, page layout architecture, spacing or grid decisions, responsive breakpoints, frontend or native UI code (iOS/SwiftUI, Android/Compose, macOS/Windows, Web/HTML/CSS/React), visual mockups, screenshot critique, or design-to-dev handoff, **activate and follow the `ui-design-aesthetic` skill** before producing solutions.

## Non-Negotiable Baseline (Always On)

1. **4/8 Spacing Grid & Tokens**: Base spacing on `space.100 = 8` with `4` fine steps (and `2 / 6 / 10` strictly for optical/icon compensation). Do not invent arbitrary odd magic values such as `13`, `15`, `17`, or `19`.
2. **Zero External Margin on Leaf Components**: Atomic/leaf UI components (`Button`, `Input`, `Badge`, `Card`, `Avatar`, etc.) must not declare external `margin`. Own all spacing in parent layout primitives (`Box`, `Stack`, `Inline`, `Grid`, `Bleed`) via `gap` and `padding`.
3. **Space-Driven Adaptation, Safe Areas & Targets**: Adapt by available window size class (supporting reflow down to `320` width and dynamic font scaling), never by hardcoded device type. Keep interactive controls inside native safe areas and away from desktop window bottom edges. Meet minimum hit targets: iOS `44×44 pt`, Android `48×48 dp`, Desktop pointer `≥ 32×32 px` (touch `44×44`).
4. **Whitespace Over Noise & Anti-Slop Aesthetics**: Use proximity and whitespace before reaching for dividers or nested borders. Avoid generic "AI slop" styling: heavy layered shadows, rainbow/neon gradients, centered-everything layouts, flat typography hierarchy, and full-width stretched forms or prose on large screens.
5. **Visual & Redline Self-Check**: For substantial UI outputs or reviews, audit against rules `R01`–`R24`, `M01`–`M10`, and the anti-patterns blacklist `A01`–`A22` (or delegate an independent review to the `ui-design-reviewer` subagent). When previewing a runnable UI, inspect rendered screenshots at `390`, `834`, and `1440` widths and fix issues before concluding.
6. **Restrained Motion & Micro-Interactions**: Follow `motion-spec.md` (`M01`–`M10`): use `cubic-bezier(0.22, 1, 0.36, 1)` (`120–420ms`, exits faster than entrances) or calibrated springs (`bounce: 0` for layout/tabs/dialogs), max 1 prominent animation per area, zero animation on keyboard navigation, interruptible transitions, nothing jumps on state change (prefer `grid-template-rows: 0fr → 1fr` + `inert`), keep marketing effects isolated in `showcase-effects.md`, and always honor `prefers-reduced-motion: reduce`.

## Shorthand Learning Trigger

When the user writes `学习 <URL>`, `学一下 <URL>`, or `learn <URL>` (or shares a UI/design/motion URL or screenshot to learn from), automatically activate and follow the `learn-ui-reference` skill (inspect visually & extract real tokens/code, deduplicate & merge into `ui-design-aesthetic`, generate an interactive HTML showcase covering ALL learned motion/interaction templates, bump version, sync to GitHub, and report). If the opened URL turns out to be unrelated to UI/design/motion, summarize it normally and do **not** modify this plugin unless the user confirms.
