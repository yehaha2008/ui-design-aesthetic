# 官网 / 营销展示页特效参考库 v1.2（隔离区）

> [!CAUTION]
> **严格隔离边界（对应反模式 `A14`）**：本文档收录的视觉特效**仅限官网 Hero、新品发布页、作品集与演示 Demo 使用**，并且**整页最多只允许 1 处视觉戏眼（Hero Moment）**，其余区域全部退后做克制排版。**严禁将这些特效流入高频 SaaS / 原生 App 工作台或数据表单页！**

---

## 一、高表现力官网特效清单（来自 `React Bits` & `Aceternity UI`）

| 特效模式 | 来源库 | 适用戏眼位置 | 克制使用要点 |
| :--- | :--- | :--- | :--- |
| **Apple Cards Carousel** | Aceternity UI | 官网特性横向画廊 | 配合大圆角高质感图片与平滑滚动阻尼，避免塞满过多文字 |
| **3D Card / GlareHover** | Aceternity UI / React Bits | 官网主推产品卡、价格主卡 | 倾角控制在 `±6–8deg` 以内，径向光斑低透明度（`≤ 14%`），鼠标移开弹簧回正 |
| **Background Beams** | Aceternity UI | 暗色官网 Hero 底部背景 | 低饱和微光路径，确保主标题文字对比度始终 `≥ 7:1` |
| **Dither / Cloud / Ribbon Shader** | Aceternity UI / React Bits | 发布会主视觉氛围层 | 必须限制 GPU 负载并支持 `prefers-reduced-motion` 静帧回退 |
| **Text Scramble / Halftone Reveal** | React Bits / Motion Primitives | 首屏数字/关键词一次性揭示 | 仅在首次入场触发一次，严禁循环闪烁干扰阅读 |
| **Floating Dock（悬浮缩放坞）** | Aceternity UI / Motion Primitives | 官网底部演示导航 | 仅用于入口极少（≤ 6 个）的展示站，日常业务导航仍遵守 `R11` |
| **ClickSpark / ElasticMesh** | React Bits | 创意作品集、彩蛋交互 | 禁止用于常规按钮点击反馈（业务按钮统一用 `scale(0.97)`） |

---

## 二、Aceternity UI 深度拆解：苹果官网级滚动叙事与氛围特效（12 项实测参数）

以下参数直接提取自 `ui.aceternity.com` 对应组件源码页，仅限**官网 Hero、新品发布页与叙事落地页**隔离使用：

| # | 特效模式 | 核心机制与实测参数 | 适用戏眼位置 |
| :---: | :--- | :--- | :--- |
| 1 | **Sticky Scroll Reveal** | `useScroll` 监听容器进度，左侧文段逐章高亮，右侧固定视口面板平滑交叉淡变 | 官网长页功能叙事、发布页核心卖点拆解 |
| 2 | **Container 3D Scroll** | `useScroll` + `useTransform`，随滚动从 `rotateX(20deg)` 放平至 `0deg` 并微放大至 `1.0` | 产品主界面截图首屏压轴展示 |
| 3 | **Tracing Beam** | `useScroll` + `useSpring(stiffness: 500, damping: 90)` + `useTransform` 驱动左侧 SVG 进度光束（`duration: 0.2s / 10s`） | 长文章阅读目录、版本演进时间轴 |
| 4 | **Flip Words** | 弹簧 `stiffness: 100, damping: 10`，配合 `duration: 0.2s–0.3s` 模糊上移逐词翻转 | Hero 主标题关键词轮播（严禁放业务表格） |
| 5 | **Text Flipping Board** | 模拟机场翻牌器（Vestaboard）字符翻页 `rotateX: 90° → 0° → -100°` | 创意状态看板、发布会倒计时或标语墙 |
| 6 | **Hero Highlight** | 荧光底纹从左至右横向铺开绘制（`duration: 0.5s / 2s`） | 首屏核心价值句重点强调 |
| 7 | **Pointer Highlight** | 矩形选框与光标标签平滑包围关键词（`duration: 0.1s / 0.5s / 1s`） | 协作/AI 编辑产品卖点演示 |
| 8 | **Card Stack** | 3–4 张卡片错位层叠旋转，按周期或点击将顶卡翻回栈底 | 客户评价轮播、精选案例堆叠 |
| 9 | **Liquid Glass** | 曲面边缘折射光边 + `backdrop-blur-md` 磨砂回退层 | 官网悬浮控制胶囊、视觉演示控件 |
| 10 | **Aurora Background** | 纯 CSS 多重渐变位移 + `blur-[10px]`（`duration: 0.8s` 入场），原生响应 `prefers-reduced-motion` | 暗/亮色 Hero 柔和极光底纹 |
| 11 | **Lamp Effect** | `conic-gradient(var(--conic-position))` 双侧锥形光束 + `blur-2xl/3xl`（`duration: 0.8s`） | Linear 风格章节标题顶光聚光灯 |
| 12 | **Background Ripple Effect** | 网格单元格按距点击点欧氏距离错峰触发涟漪扩散 | 互动落地页背景彩蛋、品牌互动区 |

---

## 三、其余 5 大动效库深挖补充：官网表现力与创意交互特效（7 项实测参数）

以下参数提取自 `motion-primitives`、`animate-ui`、`Libraries.dev` 与 `react-bits` 真实仓库源码，严格隔离在 `A14` 边界内使用：

| # | 特效模式 | 来源库 | 核心机制与实测参数 | 适用戏眼位置 |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **TextRoll & InfiniteSlider** | Motion Primitives | `TextRoll` 逐字 `rotateX: 0 → 90`（`ease: 'easeIn'`）；`InfiniteSlider` 线性无缝跑马灯支持悬停平滑降速（`speedOnHover`）而非生硬急停 | 首屏品牌标语、合作品牌 Logo 墙 |
| 2 | **FlipButton & Clip-Path PageTransition** | Animate UI | 3D 翻转按钮（`stiffness: 280, damping: 20`，`rotateX/rotateY` 90° 双面翻折）与基于 `clip-path` 的视图擦除转场（`duration: 0.3–0.45s`） | 展示页 CTA 彩蛋、专题章节切换 |
| 3 | **MetalFX（液态金属高光环 & MetalText）** | Libraries.dev | 基于液态金属着色器的金属流光边框与内阴影字形，随指针角度反射邻近高光 | 发布会旗舰按钮、限量徽章 |
| 4 | **DistortionWaves（色散畸变波纹转场）** | Libraries.dev | 从按钮/边缘/头像向外扩散的色散 + 渐进模糊波纹，承载视图切换并保留玻璃细边 | AI 语音/新品视图转场戏眼 |
| 5 | **MagicBento（跨卡边框共振聚光矩阵）** | React Bits | `cubic-bezier(0.22, 1, 0.36, 1)` + `(0.34, 1.4, 0.64, 1)` + `scale(0.97)` 按压，单指针径向光晕同时照亮相邻多张 Bento 卡片边框，原生支持 `prefers-reduced-motion` | 官网特性 Bento 矩阵 |
| 6 | **FlowingMenu（方向感知跑马灯导航项）** | React Bits | `duration: 700–1100ms`、`cubic-bezier(0.2, 0.9, 0.2, 1)`，判断指针上下进入边并滑入横向跑马灯条 | 创意工作室全屏导航菜单 |
| 7 | **ClickSpark & StickerPeel（点击径向火花 & 拟真剥离贴纸）** | React Bits | 点击点发射 8 射线短距火花 + 贴纸折角光影剥离，均支持 `prefers-reduced-motion`（**禁止用于常规业务按钮**） | 作品集彩蛋、互动营销页 |

### Mainline Studio（Aceternity UI Pro）实勘新增 3 项高阶模版（`#55`–`#57`）

| # | 特效模式 | 核心机制与实测参数 | 适用戏眼位置 |
| :---: | :--- | :--- | :--- |
| **#55** | **Theme-Tuner & Progress Dock（实时换肤与环形进度坞）** | 底置三舱毛玻璃胶囊（`backdrop-blur-2xl`）：左舱原地展开字体切换、中舱 `-rotate-90` SVG 双环 `stroke-dashoffset` 实时映射滚动进度与章节、右舱展开品牌色预设 | 设计系统展厅、创意工作室官网、模版预览站 |
| **#56** | **Center-Stage Loupe Filmstrip（胶片轨与中央放大视窗）** | 底层横向低饱和缩略胶片轨（`192×112`、`saturate-[0.85]` + 两侧渐隐遮罩），中央浮起高清大视窗以 `translateY + blur(18px → 0px)` 交叉切换放大案例 | 作品集案例墙、模板展示廊、品牌客户成果区 |
| **#57** | **Interactive Micro-Sandbox Bento（微缩可玩双标签沙盒卡）** | 卡片内嵌入真实轻量状态机（`上线网页 ↔ Figma 设计稿` 双标签切换 / 模拟即时消息框）；**内部纯装饰迷你控件必须挂 `inert`** 避免污染热区与焦点 | 工作室服务 Bento、SaaS 产品卖点直观演示（`Show, don't tell`） |

### React Bits 2.0 实勘新增 6 项增量模版（`#58`–`#63`）

| # | 动效模式 | 归属模式 | 核心机制与实测参数 |
| :---: | :--- | :---: | :--- |
| **#58** | **Hold Button（长按液面确认按钮）** | `Operate` | `holdTime: 2000ms`、`releaseTime: 200ms`、`pressScale: 0.97`、`onTap` 拦截 `<250ms` 短按防误触 |
| **#59** | **Bell Toggle（16% 悬点阻尼铃铛开关）** | `Operate / Read` | `transform-origin: 50% 16%`、5 次衰减摆动 `820ms`、预留最长文案宽防抖、红点 `#b91c1c`（APCA `Lc = -85.4`） |
| **#60** | **Animated List（边缘渐隐与键盘滑轨列表）** | `Operate / Read` | 上下边缘渐隐遮罩、鼠标悬停 `200ms` 滑轨、键盘 `↑/↓/Home/End` 强制 `0ms` 瞬切 |
| **#61** | **Text Type（拟人变速误敲打字机）** | `Persuade / Read` | `60–120ms` 变速击键、可选误敲修正与「逐字退格 / 全选清空」，降级静帧显示完整短语 |
| **#62** | **Shiny Text（120° 金属扫光状态词）** | `Operate / Read / Persuade` | `120deg` 40% 宽柔和扫光 `2s` 周期，降级态回退纯色 `var(--foreground)` |
| **#63** | **Target Cursor（圆角吸附四角瞄准框）** | `Persuade` (`A14`) | `36px` 瞄准框 `200ms` 自动吸附目标按钮尺寸与圆角，严格隔离在局部舞台内不劫持全局指针 |

---

## 四、6 大开源 UI / 动效库选型速查表

> 注：以上 6 大开源库与 `affectUI`（共 **7 大来源**）均已完成真实源码或线上实勘参数深挖，全量 **63 套**可交互模版已收录至展厅。

| 开源库 | 仓库 & 量级 | 核心优势 | 推荐归属 |
| :--- | :--- | :--- | :--- |
| **Animate UI** | `imskyleen/animate-ui`（5.5k★） | 无头原语（Radix / Base UI / React Aria）注入动效，键盘零延迟、全可中断 | 产品工作台首选 |
| **Motion Primitives** | `ibelick/motion-primitives`（7.3k★） | 37 个精雕原语（`Morphing Dialog`、`Progressive Blur`、`Text Morph`、`Sliding Number`） | 产品工作台首选 |
| **Cult UI** | `nolly-studio/cult-ui`（8.2k★） | 154 个免费 MIT 组件 + 150+ AI Agent 块（`Dynamic Island`、`Direction-Aware Tabs`、`Shift Card`） | 产品 + AI 交互 |
| **Libraries.dev** | `Jakubantalik/Libraries.dev`（5.6k★） | 9 个零依赖 MIT AI 特效库（`Border Beam`、`Thinking Orbs`、`Voice Glow`、`Metal FX`），部分含 **SwiftUI / RN** | AI 多模态状态首选 |
| **React Bits** | `DavidHDev/react-bits`（55k★） | 242+ 文字/背景/交互特效 + 50 微组件 | 仅限官网 / 营销页 |
| **Aceternity UI** | `ui.aceternity.com`（136 项：115 组件 + 21 交互） | 深度覆盖产品微交互（Focus Cards / Compare / Lens / Stateful Button）与官网 3D 滚动叙事、极光/锥光氛围层 | 产品微交互见 `M09`；叙事与氛围见本隔离区 |
