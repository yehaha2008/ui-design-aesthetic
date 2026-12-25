---
name: ui-design-aesthetic
description: >-
  Use this skill whenever designing, implementing, refactoring, critiquing, or handing off UI/UX interfaces, layouts, spacing systems, responsive breakpoints, motion/micro-interactions, or component styling across iOS, Android, Desktop, and Web. Enforces the 24 layout rules (R01-R24), 10 motion rules (M01-M10), anti-patterns blacklist (A01-A22), visual taste benchmarks, isolated marketing showcase effects, and screenshot-based self-review.
---

# UI Design & Layout Aesthetic 技能工作流

本技能将团队的 **6 大类 24 条多端排版规范（`R01`–`R24`）**、**10 条交互动效规范（`M01`–`M10`）**、**22 条审美与动效黑名单（`A01`–`A22`）** 与 **视觉标杆基准** 转化为可执行的 4 步设计与自检流程，适用于 iOS（`pt`）/ Android（`dp`）/ Desktop（`px`/`pt`）与 Web 界面。

## 4 步标准执行流程

### Step 1 — 先定范式与空间骨架

动手画方案或写 UI 代码前，先明确 5 项结构决策（完整规则表按需查阅 [layout-spec.md](./references/layout-spec.md)）：

0. **按项目背景选定主参考体系（`layout-spec.md` 第七章）**：先识别当前项目的平台与业务类型（Apple 原生 / Android 与折叠屏 / B 端中后台 / 数据监控云平台 / 跨端协作 SaaS / Windows 桌面 / 官网发布页），命中主参考体系 + 辅助体系，并结合**六大体系 8 条共性底线**与该体系独有规范给出建议（而非千篇一律套用单一模板）。
1. **页面范式归类（`R13`–`R17`）**：属于 Feed 信息流、List-Detail 双栏、Supporting Pane 检查器、Manuscript/Form 聚焦单栏，还是渐进式披露组合？
2. **空间尺寸类与断点（`R09`–`R12`）**：按可用宽度（及 Apple `Vertical Compact` 高度紧凑态）定义断点与导航演进；必要时对照 Fluent 2（6 档）或 Ant Design（`576/768/992/1200/1600/1920`）官方阈值。
3. **栅格与安全区（`R05`–`R08`）**：声明列数（4/8/12/24）、固定 Gutter、双窗格 `24dp` 间距、动列定槽策略、平台安全区避让与 `leading/trailing` / `inline/block` 逻辑方向。
4. **间距 Token 分层（`R01`–`R04`）**：按 Small（0–8）、Medium（12–24）、Large（32–80）及 Macro（96/160）选用 `space.*` Token（宏观区域按需采用 Carbon 流体间距），不在子组件与模块间混用。

### Step 2 — 对齐审美基准与黑名单

生成方案或视觉代码前，必须读取以下参考文件校验品味边界：

- 必读审美与动效黑名单：[anti-patterns.md](./references/anti-patterns.md)（严格避开 22 类廉价感 / AI 味与动效实现反模式 `A01`–`A22`）
- 必读交互动效规范：[motion-spec.md](./references/motion-spec.md)（对齐 `M01`–`M10` 时长/弹簧阶梯、键盘零动画、可中断过渡、AI 状态机与多模态等待）
- 必读标杆基准：[taste-benchmarks.md](./references/taste-benchmarks.md)（对齐留白比例、字重对比与层级克制感）
- 按需隔离查阅（仅官网/营销发布页）：[showcase-effects.md](./references/showcase-effects.md)（`React Bits` / `Aceternity` 高表现力戏眼特效，严禁流入产品工作台）
- **多模态视觉锚点检查**：查看 `./examples/good/` 与 `./examples/bad/` 目录；若用户已放入参考截图（`*.png` / `*.jpg` / `*.webp`），先用 `read_file` 看图学习其留白、对齐与构图比例，再进行创作。

### Step 3 — 执行设计或工程落地

- **组件零外边距 + 布局原语化（`R22`）**：所有原子组件不写外部 `margin`，统一由 `Box` / `Stack` / `Inline` / `Grid` / `Bleed` 父容器控制 `gap` 与 `padding`。
- **克制动效与状态连续性（`M01`–`M10`）**：涉及状态切换、展开折叠、AI 流式思考/审批或滑动指示条时，遵循 `motion-spec.md` 的 Duration/Easing/Spring Token、键盘导航零动画、可中断过渡、纯 CSS `0fr → 1fr` + `inert`、`tabular-nums` 与 `prefers-reduced-motion: reduce`。
- **可执行设计建议输出**：当用户要求“给设计建议 / 评审”而非写代码时，逐条引用规则编号（`R01`–`R24`、`M01`–`M10`、`A01`–`A22`），直接给出可落地的目标 Token 值、断点/状态行为与修改前后对比。
- **产研交付四要素（`R23`）**：交付设计方案时明确标注 ① 动态/固定区域、② 偶数/Token 值、③ Columns/Gutter/Margin/Breakpoint、④ 以起止列而非像素 X 坐标定位模块。

### Step 4 — 多断点视觉自检与评审闭环

1. **红线自检（`R24` + `M08`）**：逐项核对 320/1920 极端宽度、跨断点连续性、200% 动态字体缩放、安全区与最小热区（iOS `44pt` / Android `48dp` / 桌面指针 `≥32px`）、零魔法硬编码，以及 `prefers-reduced-motion: reduce` 与折叠态 `inert`。
2. **可运行界面截屏复审**：若产出的是可运行网页或界面预览，使用浏览器或 Chrome DevTools 分别在 **`390`（手机）**、**`834`（平板）**、**`1440`（桌面）** 三个宽度下实际截屏观察；以设计总监视角至少挑出 2–3 个可优化点（留白呼吸感、视觉重心、对齐线、文字行宽与截断风险），直接修正一轮后再交付。
3. **独立走查（可选）**：对复杂核心页面，可调用 `ui-design-reviewer` 子代理基于本技能的规范与黑名单执行独立审计。

## 持续进化

当用户在对话中纠正了某处视觉判断或审美偏好时，主动提示用户可通过 `/learn` 将该偏好追加写入 `./references/taste-benchmarks.md` 或 `./references/anti-patterns.md`，或将喜欢/不喜欢的截图放入 `./examples/good/` 与 `./examples/bad/`。
