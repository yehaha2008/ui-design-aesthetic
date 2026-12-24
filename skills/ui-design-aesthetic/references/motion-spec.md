# 交互动效与微交互规范 v1.0（`M01`–`M08`）

> **方法论来源**：提炼自 **affectUI**（开源 Motion / Component 源码、设计系统文档与交互状态机），融合多端原生应用性能与无障碍最佳实践。  
> **规则总量**：**共 8 条核心动效规则（`M01`–`M08`）**。

---

## `M01` 动效克制铁律（4 条）

1. **单区域最多 1 个显著动效**：同一卡片、消息气泡、面板或输入区内，绝不同时并排两个互相争抢注意力的动画。
2. **退出快于进入**：用户关注新出现的内容，而离开的内容应利落退场（例如进入 `460ms` / 退出 `320ms`，或弹出 `220ms` / 收起 `160ms`）。
3. **产品工作台禁用营销装饰动效**：漂移网格、WebGL 流光背景、流光渐变标题等仅用于官网/营销落地页，禁止塞入高频业务工作台。
4. **状态切换绝不跳动（Nothing jumps）**：行高、卡片尺寸与锚点在加载、完成、报错切换时平滑过渡或预留稳定尺寸；不在组件旁重复展示相同状态信息。

---

## `M02` 时长阶梯与缓动曲线 Token 表

### 5 档 Duration 阶梯

| Token | 数值 | 典型用途 |
| :--- | :---: | :--- |
| `--motion-instant` | **`120ms`** | Hover / Press 变色、按钮按压微缩 `scale(0.97)` |
| `--motion-quick` | **`160ms`** | 淡入淡出、箭头旋转、Tooltip 显隐、滑动胶囊领先边 |
| `--motion-standard` | **`220ms`** | 菜单 / Popover 展开、高亮滑块移动、轻量分支折叠 |
| `--motion-calm` | **`320ms`** | 大卡片重排、面板伸缩、快速退出转场 |
| `--motion-slow` | **`420ms`** | 整组列表入场（每项错峰 `30–60ms`） |

### 3 条核心缓动曲线

| Token | 曲线参数 | 适用边界 |
| :--- | :--- | :--- |
| **`--motion-ease`** | `cubic-bezier(0.22, 1, 0.36, 1)` | 默认主力减速曲线（快出慢停）：进入、展开、位移、宽度渐变 |
| **`--motion-spring-pop`** | `cubic-bezier(0.34, 1.56, 0.64, 1)` | 仅用于**极小范围落定反馈**（对勾、星标、完成徽章 Pop），**严禁用于跨屏位移或弹窗** |
| **`--motion-glide`** | `cubic-bezier(0.25, 0.9, 0.3, 1)` | 水平滑动指示条、Tab / Segmented Control 胶囊平滑切换 |

---

## `M03` 五大标准动效范式

| 范式 | 变化属性 | 标准参数与适用场景 |
| :--- | :--- | :--- |
| **Rise（轻浮入场）** | `opacity` + `translateY(3–4px)` + 可选 `blur(2–3px)` | 新消息、列表行、卡片状态文案切换（文字揭示可配合 `40ms` 错峰） |
| **Pop（微弹落定）** | `scale(0.86 → 1)` 或微图标 `0.6 → 1` | 完成对勾、收藏星标、日期选中、状态确认徽章（搭配 `--motion-spring-pop`） |
| **Glide（弹性滑移）** | `left / right` 非对称或 `transform` | 分段控件胶囊、Tab 下划线、菜单高亮游标 |
| **Sheen（视口光扫）** | `background-position`（线性渐变扫光） | 骨架屏（`2.2s linear infinite`）、`Thinking…` 流光文字（`1.6–2s linear infinite`） |
| **Twinkle（错峰呼吸）** | `opacity: 1 → 0.2` 错峰延迟 | 8 射线 Spinner（`800ms linear infinite`，每条延迟 `(i - 8) * 100ms`，无需整体旋转） |

---

## `M04` 零重型库纯 CSS 高级工程技法

1. **零 JS 平滑折叠（Accordion / Drawer）**
   - 使用 CSS Grid：`grid-template-rows: 0fr → 1fr`（`380–460ms var(--motion-ease)`）配合 `opacity 240ms ease`，无需 JS 读取 `scrollHeight`；
   - 折叠态务必设置 **`inert`** 属性（防止键盘 Tab 误入隐藏区域）；
   - 头部圆角在关闭时延迟至折叠完成再恢复（`border-radius 0ms linear 380ms`）。
2. **非对称弹性胶囊（纯 CSS 物理拉伸感）**
   - 分段控件指示胶囊切换时，根据方向设置 `data-dir="right" | "left"`：
     - **向右滑动**：`right` 边领先 `160ms`、`left` 边跟随 `220ms`；
     - **向左滑动**：`left` 边领先 `160ms`、`right` 边跟随 `220ms`；
   - 配合 `[data-pressed]` 按压 `scale(0.97)`（`120ms`），无需引入物理弹簧库。
3. **`@property` 注册可动画自定义属性**
   - 使用 CSS Houdini `@property`（如 `<percentage>` / `<length>`）直接动画化径向遮罩半径 `--r`、滚动边缘 `24px` 渐隐遮罩（`160ms ease`）以及分段等宽过渡（`200ms`）。
4. **全屏视口同步光扫（Unified Shimmer）**
   - 骨架屏设置 `background-attachment: fixed; background-size: 150vw 100%;`，让同屏所有骨架块共享同一道连续扫过的光波，消除“各闪各的”割裂感。
5. **多字节字符安全拆分**
   - 逐字入场动效必须使用 `Intl.Segmenter` 按字素簇拆分（保护 Emoji 与音标不断裂）；完整文本放在 `.sr-only` 中供读屏器朗读，动画分片标记 `aria-hidden="true"`。

---

## `M05` AI / Agent 复杂交互状态机编排

### 1. Thinking / Streaming 阶段切换
- 阶段文案切换时**新旧同时渲染**：旧文案快速上滚淡出（`320ms`，`translateY(-70%) + blur(3px)`），新文案同步从下方滚入（`460ms`，`translateY(70%) + blur(3px)`）。
- 文本容器宽度随 `scrollWidth + 1` 平滑过渡（`460ms var(--motion-ease)`）。
- 完成后：Spinner 缩至 `0.6` 并旋转 `-45deg` 退场；对勾缩入 `0.6 → 1` 并做 SVG 路径描边绘制（`360ms`，延迟 `120ms`）。
- **历史已完成的思考胶囊**：挂载即标记静态态（`data-still`），跳过布局测量与 `ResizeObserver`。

### 2. Tool Call Card 状态流转（`running → success / error`）
- 失败时（`error`）自动展开详情；下次重新运行自动收起（**若用户已手动切换过展开态，则尊重用户操作不再强改**）。
- 完成徽章使用 Spring Pop（`460ms`），白色对勾延迟 `160ms` 描边绘制（`360ms`）。
- 复制图标与对勾之间通过 `scale(0.6) + blur(2px)` 交叉过渡（`200ms / 320ms`）；重试按钮 `:active` 回踢 `-60deg`（`200ms`）。

### 3. Decision / Approval 人工审批流
- 点击确认或备选操作后：**立即切换为绿色 `role="status"` 确认胶囊**，同步更新 `aria-live="polite"` 待处理计数。
- **确认停留缓冲 `1100ms`**：让用户清楚看到“已生效”，随后通过 `grid-template-rows: 1fr → 0fr`（`460ms`）+ `opacity`（`300ms`）平滑收起，并自动展开下一条待决策项。
- 全部清空后延迟 `300ms` 淡入空状态（`420ms`）。**历史审批记录在运行流中必须保持可见。**

### 4. Number Ticker 里程表数字
- 格式化后**从右向左锚定数位列身份**（个位/十位），避免 `9,999 → 10,000` 位数增加时整排乱跳。
- 强制开启 `tabular-nums`，使用 11 格 `[0..9, 0]` 滚轮 + 上下边缘渐隐遮罩（`14%` / `86%`），缓动公式采用四次方缓出 `1 - Math.pow(1 - t, 4)`；新增高位列淡入下沉（`450ms`，`translateY(-35%)`）。

---

## `M06` 表面光影、原生顶层与键盘焦点细节

- **0.5px 极细描边 + 微抬升复合阴影**（替代厚重灰框与脏阴影）：
  - **Card / Field**：`0 0 0 0.5px rgba(0, 0, 0, 0.06), 0 1px 1px -1px rgba(0, 0, 0, 0.1), 0 1px 2px 0 rgba(0, 0, 0, 0.05)`
  - **Popover / Dialog**：`0 0 0 0.5px rgba(0, 0, 0, 0.08), 0 8px 24px -6px rgba(0, 0, 0, 0.14), 0 2px 6px -2px rgba(0, 0, 0, 0.06)`
- **静默色彩纪律**：摘要文字、进度条与元信息保持低饱和中性灰，不无故添加彩色圆点、彩色光环或高饱和底色。
- **原生顶层架构（Top Layer）**：弹窗使用 `<dialog>.showModal()`、浮层/菜单使用 HTML `popover` 属性避免 `overflow` 裁切；组件内部 `z-index` 严格控制在 **`1–6`**，杜绝 `z-index: 9999` 大战。
- **精确键盘焦点环**：仅在 `:focus-visible` 显示 `2px solid` 焦点环（对比度 `≥ 3:1`），外部控件 `outline-offset: 2px`，滚动区/表格单元格内部 `outline-offset: -2px`；文本输入框改为强化边框。

---

## `M07` 指针精度与触控自适应

- 在桌面端可使用紧凑控件高度（`24 / 28 / 32px`）；
- 在 `@media (pointer: coarse)` 触控环境下自动放大交互热区至 **`32–44px`**（重要头部行如工具调用卡标题可达 **`52px`**），并将输入框字号升至 **`16px`** 防止 iOS 自动放大页面。

---

## `M08` 无障碍动效降级红线

所有位移动画、模糊、缩放、循环光扫与 `rAF` 数字滚动，必须完整响应 `@media (prefers-reduced-motion: reduce)`：
- 关闭或缩短至 `1ms`，移除 `animation` 与循环渐变位移；
- 光扫文字回退为纯色 `-webkit-text-fill-color: currentColor`；
- **完整保留所有状态切换、计数更新与可读文本**，不能因禁用动效而丢失反馈。
