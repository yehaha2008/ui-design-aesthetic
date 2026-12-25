# 官网 / 营销展示页特效参考库 v1.1（隔离区）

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

## 三、6 大开源 UI / 动效库选型速查表

| 开源库 | 仓库 & 量级 | 核心优势 | 推荐归属 |
| :--- | :--- | :--- | :--- |
| **Animate UI** | `imskyleen/animate-ui`（5.5k★） | 无头原语（Radix / Base UI / React Aria）注入动效，键盘零延迟、全可中断 | 产品工作台首选 |
| **Motion Primitives** | `ibelick/motion-primitives`（7.3k★） | 37 个精雕原语（`Morphing Dialog`、`Progressive Blur`、`Text Morph`、`Sliding Number`） | 产品工作台首选 |
| **Cult UI** | `nolly-studio/cult-ui`（8.2k★） | 154 个免费 MIT 组件 + 150+ AI Agent 块（`Dynamic Island`、`Direction-Aware Tabs`、`Shift Card`） | 产品 + AI 交互 |
| **Libraries.dev** | `Jakubantalik/Libraries.dev`（5.6k★） | 9 个零依赖 MIT AI 特效库（`Border Beam`、`Thinking Orbs`、`Voice Glow`、`Metal FX`），部分含 **SwiftUI / RN** | AI 多模态状态首选 |
| **React Bits** | `DavidHDev/react-bits`（55k★） | 242+ 文字/背景/交互特效 + 50 微组件 | 仅限官网 / 营销页 |
| **Aceternity UI** | `ui.aceternity.com`（136 项：115 组件 + 21 交互） | 深度覆盖产品微交互（Focus Cards / Compare / Lens / Stateful Button）与官网 3D 滚动叙事、极光/锥光氛围层 | 产品微交互见 `M09`；叙事与氛围见本隔离区 |
