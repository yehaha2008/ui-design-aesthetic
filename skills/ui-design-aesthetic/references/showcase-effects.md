# 官网 / 营销展示页特效参考库（隔离区）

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

## 二、6 大开源 UI / 动效库选型速查表

| 开源库 | 仓库 & 量级 | 核心优势 | 推荐归属 |
| :--- | :--- | :--- | :--- |
| **Animate UI** | `imskyleen/animate-ui`（5.5k★） | 无头原语（Radix / Base UI / React Aria）注入动效，键盘零延迟、全可中断 | 产品工作台首选 |
| **Motion Primitives** | `ibelick/motion-primitives`（7.3k★） | 37 个精雕原语（`Morphing Dialog`、`Progressive Blur`、`Text Morph`、`Sliding Number`） | 产品工作台首选 |
| **Cult UI** | `nolly-studio/cult-ui`（8.2k★） | 154 个免费 MIT 组件 + 150+ AI Agent 块（`Dynamic Island`、`Direction-Aware Tabs`、`Shift Card`） | 产品 + AI 交互 |
| **Libraries.dev** | `Jakubantalik/Libraries.dev`（5.6k★） | 9 个零依赖 MIT AI 特效库（`Border Beam`、`Thinking Orbs`、`Voice Glow`、`Metal FX`），部分含 **SwiftUI / RN** | AI 多模态状态首选 |
| **React Bits** | `DavidHDev/react-bits`（55k★） | 242+ 文字/背景/交互特效 + 50 微组件 | 仅限官网 / 营销页 |
| **Aceternity UI** | `ui.aceternity.com`（119+ 免费组件） | 针对落地页的 3D 卡片、Apple 轮播、光束与模板 | 仅限官网 / 营销页 |
