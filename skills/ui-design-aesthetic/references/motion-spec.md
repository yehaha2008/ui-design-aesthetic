# 交互动效与微交互规范 v1.4（`M01`–`M10`）

> **方法论来源**：提炼自 **affectUI**、**Animate UI**、**Motion Primitives**、**Cult UI**、**Libraries.dev**、**Aceternity UI**、**React Bits**、**Emil Kowalski (`emilkowalski/skills`)** 与 **Apple WWDC Fluid Interfaces** 的开源源码、设计系统文档与交互状态机，融合多端原生应用性能与无障碍最佳实践。  
> **规则总量**：**共 10 条核心动效规则（`M01`–`M10`）**。

---

## `M01` 动效克制铁律（7 条）

1. **单区域最多 1 个显著动效**：同一卡片、消息气泡、面板或输入区内，绝不同时并排两个互相争抢注意力的动画。
2. **退出快于进入**：用户关注新出现的内容，而离开的内容应利落退场（例如进入 `460ms` / 退出 `320ms`，或弹出 `220ms` / 收起 `160ms`）。
3. **产品工作台禁用营销装饰动效**：漂移网格、WebGL 流光背景、流光渐变标题等仅用于官网/营销落地页，禁止塞入高频业务工作台（营销特效参考独立文档 [showcase-effects.md](./showcase-effects.md)）。
4. **状态切换绝不跳动（Nothing jumps）**：行高、卡片尺寸与锚点在加载、完成、报错切换时平滑过渡或预留稳定尺寸；不在组件旁重复展示相同状态信息。
5. **“每天打开 50 次”克制律**（来自 Animate UI）：高频菜单、下拉、Popover 的动效必须快且不打扰——只交代“从哪来、到哪去”，立刻退场把舞台让给任务本身。
6. **键盘导航零动画（Nothing on keyboard navigation）**：用户用方向键 `←/→/↑/↓` 快速切换菜单、Tab 或列表项时跳过过渡动画（`0ms`），绝不让动画拖慢键盘肌肉记忆。
7. **全量可中断与原语注入**：连续点击或快速反向操作时，动画必须从当前帧平滑折返绝不阻塞吞事件；高频可连击控件（Toast / Toggle）优先用可自动折返的 CSS Transition 或 Spring，**禁用会归零重播的 `@keyframes`**；架构上优先在无头原语层（Radix / Base UI / React Aria）注入动效，且**单组件严禁混装两套动效引擎（如 GSAP + Motion）**。
8. **入场与触发底线**：严禁 `scale(0)` 凭空出现（改用 `scale(0.9–0.97) + opacity: 0`）；UI 控件严禁使用 `ease-in`（开头迟滞显卡顿）；Popover/Dropdown/Tooltip 必须以触发点为 `transform-origin`（居中弹窗豁免）；Hover 动效必须包裹在 `@media (hover: hover) and (pointer: fine)` 中，防止触屏点击触发幽灵悬停。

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

### 5 条核心缓动曲线

| Token | 曲线参数 | 适用边界 |
| :--- | :--- | :--- |
| **`--motion-ease`** | `cubic-bezier(0.22, 1, 0.36, 1)` | 默认主力减速曲线（快出慢停）：进入、展开、位移、宽度渐变 |
| **`--motion-spring-pop`** | `cubic-bezier(0.34, 1.56, 0.64, 1)` | 仅用于**极小范围落定反馈**（对勾、星标、完成徽章 Pop），**严禁用于跨屏位移或弹窗** |
| **`--motion-glide`** | `cubic-bezier(0.25, 0.9, 0.3, 1)` | 水平滑动指示条、Tab / Segmented Control 胶囊平滑切换 |
| **`--motion-family`** | `cubic-bezier(0.26, 0.08, 0.25, 1)` | 来自 Cult UI `FamilyDrawer`：多视图无缝高度抽屉与 `0.27s` 切换专用 |
| **`--motion-elastic-release`** | `cubic-bezier(0.2, 0.8, 0.2, 1)` | 来自 React Bits `ElasticSlider`：`280ms` 超界回弹与丝滑释放 |

### 11 档 Spring 物理弹簧阶梯（跨端源码实测）

提炼自 **Animate UI**、**Motion Primitives**、**Cult UI** 与 **Aceternity UI** 开源组件源码，可直接映射至 Motion / SwiftUI / Jetpack Compose：

| 交互场景 | 源码实测 Spring 参数 | 体感特征 |
| :--- | :--- | :--- |
| **高亮滑块 / Tooltip 跟随** | `stiffness: 300–350, damping: 35` | 极速利落、几乎无回弹 |
| **自动高度折叠 / Tab / Switch** | `stiffness: 300, damping: 30, bounce: 0, restDelta: 0.01` | 零过冲、精准停稳 |
| **灵动岛 / 共享元素形变** | `stiffness: 400, damping: 25–30` | 高响应、紧凑有弹性 |
| **文字形变 / 滑动数字** | `stiffness: 280, damping: 18, mass: 0.3` | 轻质量微弹、灵动不拖沓 |
| **常规弹窗 / 展开卡片** | `stiffness: 150–200, damping: 20–25`（弹窗 `bounce: 0`，卡片 `bounce ≤ 0.2`） | 沉稳舒展 |
| **柔和磁吸反馈（Magnetic）** | `stiffness: 26.7, damping: 4.1, mass: 0.2` | 轻盈吸附跟随指针（慎用于高频表单） |
| **滚动追踪进度束（Tracing Beam）** | `stiffness: 500, damping: 90` | 高刚度强阻尼，紧贴滚动条无滞后晃动 |
| **滚动缩放导航栏（Resizable Navbar）** | `stiffness: 200, damping: 50` | 沉稳过阻尼收缩为悬浮胶囊，无回弹干扰 |
| **词组翻转（Flip Words）** | `stiffness: 100, damping: 10`（**仅限标题/营销**） | 轻盈浮起微弹，禁用在高频业务表单 |
| **原地胶囊展开面板（MorphSurface）** | `stiffness: 550, damping: 45, mass: 0.7`（次级 `500/35`、`350/22`） | 紧凑高响应原地展开，无拖泥带水 |
| **无头物理开关（AnimatedSwitch）** | `stiffness: 300, damping: 25, bounce: 0` | 搭配按压微拉伸，零过冲精准停稳 |

### 品牌人格 × 物理性格决策表（严禁同产品内精神分裂）

| 物理性格 | 参数倾向 | 适配产品类型 |
| :--- | :--- | :--- |
| **精密零回弹** | `cubic-bezier(0.22, 1, 0.36, 1)` 或 `bounce: 0` | 效率工具、B 端后台、系统级原生 App |
| **轻质量微弹** | `mass: 0.3, damping: 18–25`（极轻微弹性） | 消费级 App、AI 助手、内容社区 |
| **先锋表现力** | 强回弹 / 3D / 磁吸 / 液态金属 | **仅限**创意官网、新品发布页、交互 Demo |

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
6. **120Hz / 8ms 性能红线（来自 `emilkowalski/animation-performance`）**
   - 按 120Hz 屏幕 **`8ms`/帧**（60Hz `16.7ms`）预算设计，绝不以高配 MacBook 体感代替中端机实测。
   - **严禁 `transition: all`**，必须显式列出动画属性；默认只动画化合成层属性 `transform` 与 `opacity`（图表柱形优先 `transform: scaleY()` 替代 `y / height` 几何过渡；氛围背景切换优先用叠层 `opacity` 替代 `background` 简写重绘过渡；阴影动画优先测用 `filter: drop-shadow()` 替代逐帧重绘的 `box-shadow`）。
   - **严禁在父元素上动画化继承型 CSS 变量来驱动子元素 `transform`**（每次改动会触发全量后代样式重算，列表一长立刻掉帧），应直接写入目标元素 `style.transform`。
   - **严禁在 React `setState` 中逐帧驱动动画**（`rAF` / `pointermove` / `scroll` 回调应直接写 `ref.current.style` 或 MotionValue）。
   - 动画化 `filter: blur()` 严格控制在 **`< 20px`**（Safari 高模糊极易掉帧）；**`will-change: transform` 仅在实测出现 1px 抖动或掉帧后局部添加**，严禁挂在 `*` 或大容器上。
   - 与路由切换、数据拉取或水合并发的动效（如导航激活滑块），优先用 CSS / WAAPI 移出主线程。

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

所有位移动画、模糊、缩放、循环光扫与 `rAF` 数字滚动，必须完整响应三项独立系统偏好：
- **`@media (prefers-reduced-motion: reduce)`**：关闭或缩短至 `1ms` / 柔和纯透明度 Crossfade，折叠所有 stagger 延迟让组内元素同时显现；光扫文字回退纯色 `-webkit-text-fill-color: currentColor`；**完整保留所有状态切换、计数更新与可读文本**。
- **`@media (prefers-reduced-transparency: reduce)`**：毛玻璃/半透明浮层提高底色不透明度并移除 `backdrop-filter: blur()`。
- **`@media (prefers-contrast: more)`**：浮层切换为近实底并补足高对比度边框。

### 群组编排与苹果级触控物理（来自 `emilkowalski/choreograph` & `apple-design`）
1. **群组选角（Cast First）**：多元素联动前先分角——**Lead（主角：先动、位移最大） / Support（配角：更短更轻跟随） / Decoration（装饰：仅淡入或不移动） / Static（静止：含已被外层带着走的容器）**。
2. **单容器单入场 & 禁止节拍器 Stagger**：外层抽屉/面板滑入时，内部子项不得再叠加错峰入场；高频菜单/命令面板禁用 stagger；必须错峰时严禁机械等间隔，应按主次递减间距且产品 UI 总耗时 **`≲300ms`**；退场时全员同步、更短更轻（禁用反向 stagger）。
3. **退场立刻让出布局流**：元素移除或容器内切视图时，令离开元素立即脱离文档流（Motion `AnimatePresence mode="popLayout"` 或 `position: absolute`），让兄弟元素在它淡出的同时滑入补位。
4. **苹果级触控与动量投射**：按下即反馈（`pointerdown` 而非 `click`）；拖拽用 `setPointerCapture` 并保留抓握偏移实现 1:1 跟手；松手用指数衰减投射落点 `projected = current + (v/1000)·d/(1-d)`（`d ≈ 0.998`）再把松手速度无缝交给 Spring；超界使用橡胶阻尼 `(overshoot·dim·0.55)/(dim + 0.55·|overshoot|)` 替代生硬撞墙。

---

## `M09` 高质感产品微交互模版（20 种）

提炼自 **Motion Primitives**、**Cult UI**、**Aceternity UI**、**Animate UI** 与 **React Bits**，均服务于“交代空间因果、降低切换迷失感”：

1. **共享元素形变（Morphing Dialog / Popover / Toolbar）**
   - 使用 FLIP（`getBoundingClientRect` + `transform`）或 Motion `layoutId`，让触发卡片平滑展开变形为详情弹窗，收起时原路缩回，消除弹窗“凭空闪现”的割裂感。
   - 推荐弹簧：`stiffness: 400, damping: 25–30`（或 `stiffness: 300, damping: 30, bounce: 0`）。
2. **渐进式边缘模糊（Progressive Blur）**
   - 在可滚动列表/悬浮导航边缘，叠加 4–6 层递增 `backdrop-filter: blur(1px → 8px)` 与 `mask-image` 渐变遮罩，替代生硬的纯色渐变条，呈现通透的原生层次感。
3. **方向感知切换（Direction-Aware Tabs）**
   - 根据 `nextIndex - prevIndex` 正负自动决定面板从左侧还是右侧滑入（结合 `M04` 非对称滑块胶囊）；若通过键盘方向键触发，遵守 `M01` 直接 `0ms` 瞬切。
4. **悬停渐进揭示卡（Shift Card）**
   - 静止态只展示标题与核心状态；Hover / Focus-within 时通过 CSS Grid `0fr → 1fr` 平滑揭示次级元信息与操作按钮，隐藏态务必挂载 `inert`。
5. **聚焦对比卡组（Focus Cards）**
   - 鼠标移入某张卡片时，对兄弟卡片施加轻微 `blur-sm` 与 `scale-[0.98–0.99]`（`150–300ms`），强化当前焦点视觉层级而不改变网格占位。
6. **方向感知悬停层（Direction-Aware Hover）**
   - 基于指针进入象限角（`atan2`）判断从上/右/下/左哪一侧滑入遮罩文案，背景图同步轻放大（`scale-[1.15]`，`duration: 0.2s–0.5s`），赋予画廊与媒体卡真实空间因果。
7. **多态反馈按钮（Stateful Button）**
   - 将提交按钮本身升级为状态机（`Idle → Spinner → Checkmark → Idle`），宽高过渡平滑、绝不跳动（`duration: 0.2s–0.3s`），省去按钮旁重复的状态文字。
8. **对比滑块与局部放大镜（Compare Slider & Lens）**
   - **Compare Slider**：通过拖动分割线（`radial-gradient(50px–100px at left, white, transparent)` 柔光分割束，支持 3D 展示态 `rotateX(15deg) translateZ(80px)`）直观对比前后版本；
   - **Lens**：跟随指针呈现圆形放大遮罩（`radial-gradient(circle 85px at x y, black 100%, transparent 100%)`，`duration: 0.3s`），适用于设计稿细节核查与摄影预览。
9. **滚动收缩导航栏（Resizable Navbar）**
   - 页面滚动超过阈值后，顶部全宽导航平滑收缩为带 `backdrop-blur-md` 的居中悬浮胶囊，使用过阻尼弹簧（`stiffness: 200, damping: 50`），兼顾首屏大气与滚动后阅读面积。
10. **占位轮播消散输入框与分步加载器（Vanish Input & Multi-Step Loader）**
    - **Vanish Input**：多条示例 Prompt 自动滑入轮播，提交瞬间输入文字缩放淡出或粒子消散（`duration: 0.3s, scale-50`）；
    - **Multi-Step Loader**：长任务期间居中高亮当前步骤，上下辅以径向渐隐遮罩（`radial-gradient(900px at center, transparent 30%, white)` + `backdrop-blur-2xl`，`duration: 0.5s`）收敛视线。
11. **悬停径向聚光卡（Spotlight）**（Motion Primitives）
    - 使用 `useSpring(0, { bounce: 0 })` 平滑跟随指针在卡片表面投影低饱和径向光晕，提示当前可交互焦点。
12. **共享字符平滑形变（TextMorph）**（Motion Primitives）
    - 使用 `stiffness: 280, damping: 18, mass: 0.3` 与 `layoutId`，同字符平滑位移动画替代生硬交叉淡入（如 `Save ↔ Saved`、`Confirm ↔ Continue`）。
13. **动态宽高展开工具栏（ToolbarExpandable）**（Motion Primitives）
    - 使用 `bounce: 0.1, duration: 0.25s`，单胶囊按内容实测宽高无缝展开/切换子面板，绝无跳动。
14. **多视图无缝高度抽屉（FamilyDrawer）**（Cult UI）
    - 使用标志性缓动 `[0.26, 0.08, 0.25, 1]` / `[0.25, 1, 0.5, 1]`、`duration: 0.27s`、`scale: 0.96 → 1`，在多步抽屉视图间丝滑过渡容器高度。
15. **胶囊原地变形指令面（MorphSurface）**（Cult UI）
    - 使用 `stiffness: 550, damping: 45, mass: 0.7` 与 `layoutId`，紧凑按钮原地展开为 AI 提示词/反馈面板。
16. **物理弹性重排列表（SortableList）**（Cult UI）
    - 使用 `bounce: 0–0.2`、`duration: 0.12–0.4s` 与 `layoutId` 实现 FLIP 行重排、拖拽抬升与完成折叠。
17. **实时占比投票条（ChoicePoll / VoteTally）**（Cult UI）
    - 点击选项后平滑伸缩占比进度条，配合 `tabular-nums` 防数字抖动。
18. **路径描边勾选与零过冲开关（AnimatedCheckbox & Switch）**（Animate UI）
    - Checkbox 采 `duration: 0.2s`、`scale: 0.95 → 1.05` + SVG `pathLength: 0 → 1` 描边；Switch 采 `stiffness: 300, damping: 25, bounce: 0`。
19. **图标微弹复制与液态填充按钮（CopyButton & LiquidButton）**（Animate UI）
    - CopyButton 采 `duration: 0.25s`、`scale: 0 ↔ 1` 交叉切图标；LiquidButton 采 `duration: 0.3s`、`ease: [0.25, 0.1, 0.35, 1]` 由底向上液态灌注。
20. **超界橡胶拉伸滑块（ElasticSlider）**（React Bits）
    - 采 `duration: 280ms`、`cubic-bezier(0.2, 0.8, 0.2, 1)`，拖过 `0%`/`100%` 边界时按体积守恒（`scaleX` 与 `1/scaleX`）橡胶拉伸并放大端侧图标（`scale(1 → 1.35)`），松手回弹，原生响应 `prefers-reduced-motion`。

---

## `M10` AI 多模态等待与反馈特效（来自 `Libraries.dev`）

AI 产品最核心的体验痛点是模型思考/语音/生图那 `3–10s` 的等待焦虑。**铁律：同一时刻画面内只允许 1 个焦点在呼吸。**

| 模版 | 源码实测节奏与机制 | 适用场景 |
| :--- | :--- | :--- |
| **Border Beam（绕边流光）** | `line 3.1s` / `pulse 2.3s` / `rotate 1.96s`；纯 CSS `@property --beam-angle` 或 `conic-gradient` 沿圆角边缘柔和扫过 | AI 输入框激活态、Agent 运行中卡片边框 |
| **Thinking Orbs / Voice Glow / Ring** | 极低对比柔和光球呼吸 + 随音量振幅形变的环形光晕（`Libraries.dev` 提供 React / SwiftUI / React Native 多端参考） | 语音对话、AI 思考中等待态 |
| **Liquid Gooey（液态粘连）** | SVG `feGaussianBlur` + `feColorMatrix` alpha 阈值融合（极克制使用） | 胶囊按钮展开合并、多选气泡聚合 |
| **Image Generation Mosaic Loader** | 从低分辨率彩色马赛克网格随进度逐格清晰演变为成图 | AI 生图、视觉内容加载过渡 |
| **BotAvatars（动态表情智能体头像）** | 2D Canvas 矢量充气造型 + 眨眼/环顾微动作，内置 `idle / working / sleeping` 三态交叉动画，零 WebGL 依赖，支持 `prefers-reduced-motion` 静帧 | Agent 在线状态人格化表达（补齐 `Libraries.dev` 9/9 开源包） |
| **`#66` Rotary Dial ↔ Station List Scrub Morph（旋钮刻度盘与频率列表双态切换）** | 阻尼弧形刻度旋钮 + 首位补零 `tabular-nums` 频率数字，260ms `cubic-bezier(0.22, 1, 0.36, 1)` 切换至居中红色播放定线纵向列表与底部深炭微型频率胶囊；支持中途折返，`prefers-reduced-motion` 回退至离散步进按钮与静态列表 | 移动端音频/电台、智能家居温控与硬件伴侣 App（源自 Geex Arts / Slava Kornilov Radio 实拍视频） |
