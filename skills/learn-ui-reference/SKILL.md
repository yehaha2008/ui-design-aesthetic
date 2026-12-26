---
name: learn-ui-reference
description: >-
  Use this skill whenever the user says "学习 <URL>", "学一下 <URL>", "learn <URL>", or shares a UI design system URL, interactive/motion showcase website, GitHub UI component repository, or interface screenshot asking to extract its design/motion rules or update the ui-design-aesthetic plugin. Automates visual inspection, token/motion extraction, deduplicated merging into references/examples, and versioned sync.
---

# Learn UI Reference 自动化审美学习流水线

将任意优秀设计系统、交互动效网站、开源 UI 仓库或界面截图，转化为 `ui-design-aesthetic` 插件中可复用、可校验的布局规则、动效 Token、反模式、多模态参考图，以及**全量可交互的动效样式模版展厅页面**。

## 6 步标准学习流程

### Step 1 — 视觉实勘与源码溯源

1. **打开、首屏与半屏滚动实勘**：使用内置浏览器或 Chrome DevTools 访问目标网址，等待完全渲染后截取首屏与核心交互态（如下拉、Tab 切换、展开、审批确认、加载态）；若是长网页，额外做**半屏步进滚动实勘**，捕捉中段章节衔接断裂、重复节奏与 `position: sticky` 遮挡问题，绝不只看 Hero 下结论。
2. **定位真实规范源**：优先查找站点的 Docs、Design System / Tokens 页面、开源 GitHub 仓库或免费组件源码，用真实参数代替肉眼猜想。
3. **双源实勘边界声明（借鉴 `explain-interface`）**：输出分析时必须显式说明信息来源与盲区——**脚本化浏览器**看到的是最终计算样式与实时动画（盲区是未访问的宽度/交互态）；**静态源码**看到的是原始 Token 与响应式变体（盲区是层叠胜出与运行时注入值）。
4. **遵守边界**：仅分析公开/免费可访问的内容；不绕过登录态、付费墙或验证码。若打开后发现该链接**与 UI / 视觉设计 / 交互动效无关**，仅做正常摘要汇报并停止，不要污染 `ui-design-aesthetic` 插件。

### Step 2 — 整页 5 层解剖 + 防学歪过滤门（对照 `R01`–`R24` / `craft-and-copy`）

先过 **设计师 4 问 + 防学歪过滤门**（答不出来或属于纯模板套壳就不要收录，防止规则库膨胀或趋同）：
1. **结构决策（Why）**：它为了服务什么业务目标与用户任务才这样排版/动效？
2. **主次权重（Hierarchy）**：画面里谁是唯一视觉戏眼，其余元素是怎么“退后”的？
3. **频次边界（50×/day 测试）**：如果用户每天高频点 50 次会不会觉得烦或拖慢心流？
4. **可迁移机制与反场景（Transferable & Anti-Context）**：剥掉品牌皮，底层规律是什么？严禁出现在哪些项目类型里？
5. **反趋同与真实性过滤（`A23` / `A25`）**：识破并拒收无题材支撑的“反 AI 味网红套壳”（如脱离题材的米白+陶土红、纯黑+酸绿）、`01/02` 伪编号、全大写等宽眉标、罗马标题夹单个斜体词、假指标/假评价/假倒计时，以及偏离品牌色相 `>40°` 的无关蓝紫按钮。

若目标为**完整网页 / 整站设计**，按 **「5 层整页解剖法」** 系统提取：
1. **模式与叙事骨架（含 Layer 3 文案真实性）**：判定 `Operate / Read / Persuade / Experience`（及表现力 `R1–R4 × I1–I4`），拆解首屏 3 秒可读性、章节漏斗链与松紧节奏；
2. **宏观栅格与多端重排**：提取主容器锁宽、对齐轴线、章节留白阶梯（`64–160px`）、同心圆角（`inner = outer - gap`）、`overflow-x: clip` 与 `minmax(0, 1fr)` 防撑爆，以及 `1440 / 834 / 390` 重排策略；
3. **视觉世界 Token 配方**：拆解表面明度台阶（图片叠字用 `120–160px` 局部压暗而非全幅黑幕）、色彩预算与品牌色相 `±40°` 主色焦点、字体字重/字号联动字距/行高阶梯；
4. **组件语法与动效预算**：区分高频安静控件（如 `Operate` 固定 `240–260px` 实底侧栏、`8–12px` 卡片）与核心戏眼，标定可复用模版；
5. **反向挑刺与避坑（按 `Layer 3 概念 → Layer 2 结构 → Layer 1 视觉` 排序）**：注入 `dom-probe.js` 检查溢出/热区/焦点、`prefers-reduced-motion` / `prefers-reduced-transparency` 与 `inert`，只学精华、不抄缺陷。

再从以下 5 个维度核对局部细节：
- **空间与留白**：画布呼吸感、区块间距层级、内容最大宽度约束；
- **色彩与表面**：主/辅/语义色比例、极细描边与阴影层次、明暗主题映射；
- **文字与对齐**：字号/字重对比、行高韵律、`leading` 对齐轴线与 `tabular-nums`；
- **形状与控件**：圆角性格（Pill vs 克制圆角）、热区尺寸（桌面指针 vs 触控）；
- **响应与安全区**：断点重排策略、导航形态演进及可挑剔的瑕疵点。

### Step 3 — 交互动效、编排与 120Hz/8ms 性能排雷（对照 `M01`–`M10` / `A24`–`A25`）

若是交互/动效站点，重点提取可执行的工程参数并做**源码性能排雷（原站有坑必须改写后再收录，绝不照抄）**：
- **Duration 与 Easing / Spring**：精确的 `ms` 时长阶梯、`cubic-bezier(...)` 或 Spring 参数（区分进入/退出，排查原站是否误用 `ease-in` 或 `scale(0)`）；
- **核心技法与编排**：`@keyframes`、`@property`、CSS Grid `0fr → 1fr` 折叠、非对称滑块、视口同步光扫、`Intl.Segmenter` 字符安全拆分；多元素联动检查群组选角（`Lead/Support/Decoration/Static`）、单容器单入场、`popLayout` 退场让位，剔除节拍器式匀速 stagger 与反向 stagger；
- **状态机编排**：`Idle → Loading → Streaming → Success/Error → Approval` 的触发条件、中间态、停留缓冲与历史静默态；
- **120Hz/8ms 性能与无障碍排雷**：拦截 `transition: all`、父级继承 CSS 变量驱动子元素 `transform`、React `setState` 逐帧动画、`blur() > 20px` 动画、同组件混装 GSAP + Motion、未用 `@media (hover: hover) and (pointer: fine)` 隔离的悬停动效，以及缺失 `:focus-visible`、`inert`、`prefers-reduced-motion` / `prefers-reduced-transparency` 的问题。

### Step 4 — 去重合入 `ui-design-aesthetic` 插件

先读取本插件现有参考文件，**只合并增量新知，禁止盲目堆砌造成规则膨胀**：

- 布局规范：[layout-spec.md](../ui-design-aesthetic/references/layout-spec.md)
- **整页版式配方库（学完整网页必同步）**：[page-recipes.md](../ui-design-aesthetic/references/page-recipes.md)（按 `PR-XX` 沉淀整页章节骨架 + 宏观栅格 + 视觉世界 Token 配方 + 动效预算 + 实勘避坑清单）
- **像素工艺、文案纪律与三层反廉价治理**：[craft-and-copy.md](../ui-design-aesthetic/references/craft-and-copy.md)（沉淀新发现的文案底线、CSS 硬坑与反趋同规则）
- 动效规范：[motion-spec.md](../ui-design-aesthetic/references/motion-spec.md)
- 官网营销特效隔离库：[showcase-effects.md](../ui-design-aesthetic/references/showcase-effects.md)
- 审美与动效黑名单：[anti-patterns.md](../ui-design-aesthetic/references/anti-patterns.md)（`A01`–`A25`）
- 标杆品味基准：[taste-benchmarks.md](../ui-design-aesthetic/references/taste-benchmarks.md)
- **结构化检索索引（必同步）**：将新提炼的整页配方（`page_recipes`）与动效条目（`motion_templates`，含 `why` / `modes_allowed` / `physics` / `params` / `anti_context` / `keywords`）同步写入 [knowledge-base.json](../ui-design-aesthetic/data/knowledge-base.json)，并运行 `python3 ../ui-design-aesthetic/scripts/recommend-design.py` 校验可正常命中。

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
- 滑块/高亮胶囊使用高对比度语义色（如 `--primary` / `--primary-foreground`）并配合 `ResizeObserver` 动态重算位置，确保暗色与亮色主题都清晰可见；
- **持久化 DOM（禁 `A20`）**：凡需播放 `transition` 的交互组件（卡片栈、进度/投票条、里程表数字等），必须初始化挂载一次 DOM，点击/更新时只改 `style` / `textContent` 或使用 FLIP，严禁在回调里 `innerHTML = ''` 重建节点（确需重建做 FLIP/重置时标注 `/* allow-wipe */`）；
- **语义表面与忠实还原（禁 `A21`）**：大面积组件与翻牌格严禁使用 `bg-[var(--foreground)]` 造成暗色刺眼白块；忠实还原核心交互机制（如真双半片翻页），演示词条严格去尾空格；
- **舞台余量（禁 `A22`）**：层叠、3D 翻转、放大、阴影舞台按最大位移预留 `min-height` 与内边距，保证静默态即层次清晰不被裁切；
- **新增成果置顶高亮**：每次新学习并增补交互/设计卡片时，必须为本批新卡片标记 `data-new="true"` 与 `NEW` 徽章，默认按「最新优先」置顶展示在展厅首屏，并更新顶部「本次新增」条与「仅看新增」一键筛选；
- **同步桌面端独立入口**：每次更新展厅后，必须用**真实文件复制（禁止软链接，避免 Gemini 桌面端沙盒拦截 `~/.gemini`）**同步更新 `~/.gemini/config/plugins/ui-design-aesthetic/showcase/motion_templates_showcase.html` 与 `~/Desktop/交互动效选型台.html`（确保桌面端双击与外部沙盒均可直接读取最新版，并在独立浏览器打开时自动启用明暗主题回退）；
- **自动化质检 + 真渲染验真（必跑）**：写完展厅后先运行校验脚本通过全部静态断言，再在浏览器工具可用时打开页面检查暗/亮主题视觉与实际点击动效，确认无异常后再交付：
  ```bash
  python3 ~/.gemini/config/plugins/ui-design-aesthetic/skills/learn-ui-reference/scripts/validate-showcase.py <path/to/showcase.html>
  ```

### Step 6 — 版本递增、校验与自动同步

1. 确保本次交互展厅已通过 `validate-showcase.py` 全部静态检查；
2. 递增插件根目录 `plugin.json` 的语义版本号并校验 JSON 合法性（`jq . ~/.gemini/config/plugins/ui-design-aesthetic/plugin.json`）；
3. 必要时更新 `README.md` 目录说明；
4. 直接运行内置原子同步脚本推送至公开插件仓库，并按需联动同步私有总备份仓库（均复用 Antigravity 已连接的 GitHub 插件 `gh api`，无需打开 Chrome，可同时推送文本规范与 `.png`/`.jpg`/`.webp` 二进制截图）：
   ```bash
   python3 ~/.gemini/config/plugins/ui-design-aesthetic/skills/learn-ui-reference/scripts/sync-to-github.py -m "feat: learn <site> (vX.Y.Z)"
   python3 ~/.gemini/config/plugins/skills-backup/skills/backup-skills/scripts/backup-skills.py --message "backup: ui-design-aesthetic vX.Y.Z"
   ```
   若 GitHub 插件未连接或推送失败，明确提示用户检查 **Plugins → GitHub → Accounts** 后再重试；
5. 向用户简洁汇报：**学到了哪些增量规则/参数、改了哪些文件、交互展厅链接、GitHub 提交链接以及是否发现可借鉴的反例或瑕疵**。
