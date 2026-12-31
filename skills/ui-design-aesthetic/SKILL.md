---
name: ui-design-aesthetic
description: >-
  Use this skill whenever designing, implementing, refactoring, critiquing, or handing off UI/UX interfaces, layouts, spacing systems, responsive breakpoints, motion/micro-interactions, or component styling across iOS, Android, Desktop, and Web. Enforces the 24 layout rules (R01-R24), 10 motion rules (M01-M10), 25 aesthetic/motion/craft anti-patterns (A01-A25), pixel craft & UI copywriting discipline, visual taste benchmarks, isolated marketing showcase effects, and screenshot-based self-review.
---

# UI Design & Layout Aesthetic 技能工作流（v2.4）

本技能将团队的 **6 大类 24 条多端排版规范（`R01`–`R24`，含 6 大体系对比与项目路由）**、**10 条交互动效规范（`M01`–`M10`，含 120Hz/8ms 性能红线与编排物理）**、**25 条审美/动效/工艺黑名单（`A01`–`A25`）**、**像素工艺与文案真实性规范（`craft-and-copy.md`）**、**三态界面模式（`Operate / Read / Persuade`）** 与 **本地检索/色彩/运行时算法工具** 转化为可执行的 `Brief → Build → Distill / Break → Polish` 闭环工作流。

## 4 步标准执行流程

### Step 1 — `Brief`：先扫资产、定模式、出简报

动手画方案或写 UI 代码前，先执行 3 个快速动作（完整细节见 [refinement-playbooks.md](./references/refinement-playbooks.md) 与 [layout-spec.md](./references/layout-spec.md)）：

0. **扫描既有资产并运行本地检索脚本**：在已有项目中先扫 CSS 变量 / Tailwind / 组件目录 / 字体；然后调用 `recommend-design.py` 一键生成包含**三态模式（`Operate` / `Read` / `Persuade`）**、**主/辅版式体系**、**物理性格**、**模式安全动效子集**与**冲突警告**的《设计简报》：
   ```bash
   python3 ~/.gemini/config/plugins/ui-design-aesthetic/skills/ui-design-aesthetic/scripts/recommend-design.py "<项目描述>"
   ```
   *(加 `--format tokens` 可直接输出 W3C DTCG JSON 与 CSS 变量骨架。)*
1. **锁定三态模式纪律**：`Operate`（工作台，禁用 `A14`）、`Read`（阅读，正文绝对平静）、`Persuade`（展示，整页最多 1 处 `A14` 戏眼）。
2. **页面范式与空间骨架（`R01`–`R17`）**：确认 Feed / List-Detail（`24dp` 窗格距）/ Supporting Pane / Manuscript；确认二维 Size Class（含 `Vertical Compact`）、栅格与逻辑轴方向（`leading/trailing`、`paddingInline/Block`）。

### Step 2 — 对齐审美基准与黑名单

生成方案或视觉代码前，必须读取以下参考文件校验品味边界：

- 必读审美与动效黑名单：[anti-patterns.md](./references/anti-patterns.md)（严格避开 27 类廉价感 / AI 味、性能陷阱、编排与视觉资产反模式 `A01`–`A27`）
- 必读像素工艺、文案纪律与美术指导硬闸门：[craft-and-copy.md](./references/craft-and-copy.md)（Art Direction 4 项前置锁死、生图/代码分工与零盲交红线、3 秒直白文案、Layer 3→2→1 排错、同心圆角、`overflow-x: clip`、品牌色相 `±40°` 与后台硬默认）
- 必读整页版式配方库：[page-recipes.md](./references/page-recipes.md)（按三态模式调用已验证的整页章节骨架、宏观栅格与 Token 配方 `PR-01`–`PR-XX`）
- 必读交互动效规范：[motion-spec.md](./references/motion-spec.md)（对齐 `M01`–`M10` 时长/弹簧阶梯、键盘零动画、可中断过渡、AI 状态机与多模态等待）
- 必读标杆基准：[taste-benchmarks.md](./references/taste-benchmarks.md)（对齐留白比例、字重对比与层级克制感）
- 按需隔离查阅（仅官网/营销发布页）：[showcase-effects.md](./references/showcase-effects.md)（`React Bits` / `Aceternity` 高表现力戏眼特效，严禁流入产品工作台）
- **多模态视觉锚点检查**：查看 `./examples/good/` 与 `./examples/bad/` 目录；若用户已放入参考截图（`*.png` / `*.jpg` / `*.webp`），先用 `read_file` 看图学习其留白、对齐与构图比例，再进行创作。

### Step 3 — 执行设计或工程落地

- **组件零外边距 + 布局原语化（`R22`）**：所有原子组件不写外部 `margin`，统一由 `Box` / `Stack` / `Inline` / `Grid` / `Bleed` 父容器控制 `gap` 与 `padding`。
- **克制动效与状态连续性（`M01`–`M10`）**：涉及状态切换、展开折叠、AI 流式思考/审批或滑动指示条时，遵循 `motion-spec.md` 的 Duration/Easing/Spring Token、键盘导航零动画、可中断过渡、纯 CSS `0fr → 1fr` + `inert`、`tabular-nums` 与 `prefers-reduced-motion: reduce`。
- **可执行设计建议输出**：当用户要求“给设计建议 / 评审”而非写代码时，逐条引用规则编号（`R01`–`R24`、`M01`–`M10`、`A01`–`A22`），直接给出可落地的目标 Token 值、断点/状态行为与修改前后对比。
- **产研交付四要素（`R23`）**：交付设计方案时明确标注 ① 动态/固定区域、② 偶数/Token 值、③ Columns/Gutter/Margin/Breakpoint、④ 以起止列而非像素 X 坐标定位模块。

### Step 4 — `Distill / Break / Polish`：算法质检与多断点视觉闭环

1. **`Distill` 做减法 & `Break` 压测**：按 [refinement-playbooks.md](./references/refinement-playbooks.md) 过一遍 8 项认知负荷检查清单（组块 `≤4`、单步决策、去冗余边框），并核对 `320px` 极窄、超长文案、空/加载/报错态、`200%` 字体缩放与 `prefers-reduced-motion: reduce`。
2. **算法级色彩与对比度校验**：需要生成明暗双主题色板或核查对比度时，调用 `color-audit.py`（APCA `Lc` 感知对比度 + CIE `L*` Tone 差 + 厌恶色检测）：
   ```bash
   python3 ~/.gemini/config/plugins/ui-design-aesthetic/skills/ui-design-aesthetic/scripts/color-audit.py derive "#2563EB"
   ```
3. **可运行界面截屏 + 运行时探针复审**：在 **`390`（手机）**、**`834`（平板）**、**`1440`（桌面）** 三个宽度下实际截屏，并注入执行 `scripts/dom-probe.js` 检测横向溢出、裁切、热区不足、魔法奇数与 Focus 布局抖动，区分 **`Broken`** 与 **`Awkward`**（坚持 *Repair, never redesign*）修正后再交付。
4. **独立走查（可选）**：对复杂核心页面，可调用 `ui-design-reviewer` 子代理基于本技能的规范与黑名单执行独立审计。

## 持续进化

当用户在对话中纠正了某处视觉判断或审美偏好时，主动提示用户可通过 `/learn` 将该偏好追加写入 `./references/taste-benchmarks.md` 或 `./references/anti-patterns.md`，或将喜欢/不喜欢的截图放入 `./examples/good/` 与 `./examples/bad/`。
