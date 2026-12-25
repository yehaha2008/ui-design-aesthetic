---
name: learn-ui-reference
description: >-
  Use this skill whenever the user says "学习 <URL>", "学一下 <URL>", "learn <URL>", or shares a UI design system URL, interactive/motion showcase website, GitHub UI component repository, or interface screenshot asking to extract its design/motion rules or update the ui-design-aesthetic plugin. Automates visual inspection, token/motion extraction, deduplicated merging into references/examples, and versioned sync.
---

# Learn UI Reference 自动化审美学习流水线

将任意优秀设计系统、交互动效网站、开源 UI 仓库或界面截图，转化为 `ui-design-aesthetic` 插件中可复用、可校验的布局规则、动效 Token、反模式、多模态参考图，以及**全量可交互的动效样式模版展厅页面**。

## 6 步标准学习流程

### Step 1 — 视觉实勘与源码溯源

1. **打开并截图**：使用内置浏览器或 Chrome DevTools 访问目标网址，等待完全渲染后截取首屏与核心交互态（如下拉、Tab 切换、展开、审批确认、加载态）。
2. **定位真实规范源**：优先查找站点的 Docs、Design System / Tokens 页面、开源 GitHub 仓库或免费组件源码，用真实参数代替肉眼猜想。
3. **遵守边界**：仅分析公开/免费可访问的内容；不绕过登录态、付费墙或验证码。若打开后发现该链接**与 UI / 视觉设计 / 交互动效无关**，仅做正常摘要汇报并停止，不要污染 `ui-design-aesthetic` 插件。

### Step 2 — 平面与布局解剖（对照 `R01`–`R24`）

从以下 5 个维度提炼结构化结论：
- **空间与留白**：画布呼吸感、区块间距层级、内容最大宽度约束；
- **色彩与表面**：主/辅/语义色比例、极细描边与阴影层次、明暗主题映射；
- **文字与对齐**：字号/字重对比、行高韵律、`leading` 对齐轴线与 `tabular-nums`；
- **形状与控件**：圆角性格（Pill vs 克制圆角）、热区尺寸（桌面指针 vs 触控）；
- **响应与安全区**：断点重排策略、导航形态演进及可挑剔的瑕疵点。

### Step 3 — 交互动效与状态机拆解（对照 `M01`–`M10`）

若是交互/动效站点，重点提取可执行的工程参数：
- **Duration 与 Easing / Spring**：精确的 `ms` 时长阶梯、`cubic-bezier(...)` 或 Spring 参数（区分进入/退出）；
- **核心技法**：`@keyframes`、`@property`、CSS Grid `0fr → 1fr` 折叠、非对称滑块、视口同步光扫、`Intl.Segmenter` 字符安全拆分；
- **状态机编排**：`Idle → Loading → Streaming → Success/Error → Approval` 的触发条件、中间态、停留缓冲与历史静默态；
- **无障碍与性能**：GPU 属性约束、`:focus-visible`、折叠态 `inert`、`@media (pointer: coarse)` 与 `prefers-reduced-motion: reduce`。

### Step 4 — 去重合入 `ui-design-aesthetic` 插件

先读取本插件现有参考文件，**只合并增量新知，禁止盲目堆砌造成规则膨胀**：

- 布局规范：[layout-spec.md](../ui-design-aesthetic/references/layout-spec.md)
- 动效规范：[motion-spec.md](../ui-design-aesthetic/references/motion-spec.md)
- 官网营销特效隔离库：[showcase-effects.md](../ui-design-aesthetic/references/showcase-effects.md)
- 审美与动效黑名单：[anti-patterns.md](../ui-design-aesthetic/references/anti-patterns.md)
- 标杆品味基准：[taste-benchmarks.md](../ui-design-aesthetic/references/taste-benchmarks.md)

同时维护多模态图库（**精品优先、优胜劣汰**）：
- 精选截图 + 3 句话结构化批注存入 `../ui-design-aesthetic/examples/good/`（建议控制在 `≤ 10` 张）；
- 典型反面截图 + 痛点批注存入 `../ui-design-aesthetic/examples/bad/`（建议控制在 `≤ 5` 张）。
- 仅当提炼出全新**全局底线铁律**时，才同步精炼更新 `../../rules/AGENTS.md` 与 `../../agents/ui-design-reviewer.md`。

### Step 5 — 生成全量交互式学习成果展厅（必选）

**每次学习完动效/交互网站，必须生成一个独立的交互式 HTML Artifact（`UserFacing: true`）**，现场展示本次**学到的全部动效样式模版**（不得只挑少量代表应付）：
- 使用注入的语义主题变量（兼容明暗双主题高对比度），仅引用 allowlist 的 Tailwind gstatic CDN；
- 提供**分类筛选**（产品微交互 / AI 状态与多模态 / 官网营销隔离区）和 **`模拟 prefers-reduced-motion` 开关**；
- 参数展示采用自动换行的标签徽章，**禁止出现横向滚动条 `<pre>`**；
- 弹窗/形变演示优先在卡片舞台内原地执行（**In-Stage FLIP**），避免 `position: fixed` 在滚动侧栏 iframe 中偏移错位；
- 滑块/高亮胶囊使用高对比度语义色（如 `--primary` / `--primary-foreground`）并配合 `ResizeObserver` 动态重算位置，确保暗色与亮色主题都清晰可见。

### Step 6 — 版本递增、校验与自动同步

1. 递增插件根目录 `plugin.json` 的语义版本号并校验 JSON 合法性（`jq . ~/.gemini/config/plugins/ui-design-aesthetic/plugin.json`）；
2. 必要时更新 `README.md` 目录说明；
3. 直接运行内置原子同步脚本（复用 Antigravity 已连接的 GitHub 插件 `gh api`，无需打开 Chrome，可同时推送文本规范与 `.png`/`.jpg`/`.webp` 二进制截图）：
   ```bash
   python3 ~/.gemini/config/plugins/ui-design-aesthetic/skills/learn-ui-reference/scripts/sync-to-github.py -m "feat: learn <site> (vX.Y.Z)"
   ```
   若 GitHub 插件未连接或推送失败，明确提示用户检查 **Plugins → GitHub → Accounts** 后再重试；
4. 向用户简洁汇报：**学到了哪些增量规则/参数、改了哪些文件、交互展厅链接、GitHub 提交链接以及是否发现可借鉴的反例或瑕疵**。
