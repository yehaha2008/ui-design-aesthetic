# ui-design-aesthetic（全局 UI 排版与审美插件）

将多端原生应用 **6 大类 24 条排版规范（`R01`–`R24`，`layout-spec v2.0`）**、**整页版式配方库（`Page Recipes`，`PR-01`–`PR-10`，含 5 套桌面/通用 + 5 套移动端标杆配方与 Nuvio Activity 独立原型）**、**10 条交互动效规范（`M01`–`M10`，`motion-spec v1.4`，66 条索引动效 / 72 套交互展厅模版 + 120Hz/8ms 性能红线与编排物理）**、**像素工艺、文案真实性与美术指导硬闸门（`craft-and-copy.md`）**、**27 条审美/动效/工艺黑名单（`A01`–`A27`）**、**`v2.7.0` 结构化 BM25 设计简报引擎**、**三态界面模式（`Operate / Read / Persuade`）**、**APCA-W3 & HCT 色彩算法** 与 **运行时 DOM / 抖动探针** 打包为 Antigravity 全局插件，所有项目和 Agent 自动生效。

## 目录结构

```text
ui-design-aesthetic/
├── plugin.json                              # 插件清单
├── rules/AGENTS.md                          # 全局常驻精炼铁律 + 技能路由触发
├── agents/ui-design-reviewer.md             # 独立 UI 审美与红线走查子代理
└── skills/
    ├── learn-ui-reference/
    │   ├── SKILL.md                         # 自动学习新 UI/动效网站并去重合入规范
    │   └── scripts/
    │       ├── sync-to-github.py            # 通过 GitHub 插件一键原子同步（含截图）
    │       └── validate-showcase.py         # 展厅静态质检（拦截 A20–A22 与脏数据）
    └── ui-design-aesthetic/
        ├── SKILL.md                             # Brief → Build → Distill/Break → Polish 执行流 (v2.4)
        ├── data/
        │   └── knowledge-base.json              # 结构化索引：3 模式 + 6 体系 + 10 整页配方 + 66 动效 + 8 决策规则
        ├── scripts/
        │   ├── recommend-design.py              # 本地 BM25 设计简报与 DTCG/CSS Token 生成器
        │   ├── color-audit.py                   # APCA-W3 感知对比度 + CIE L* Tone + 厌恶色修正 + 双主题派生
        │   └── dom-probe.js                     # 浏览器运行时探针（溢出/裁切/热区/4-8 间距/Focus 抖动）
        ├── references/
        │   ├── layout-spec.md                   # 24 条排版规范 + 6 大体系特征/共性/项目路由 (v2.0)
        │   ├── page-recipes.md                  # 整页版式配方库（章节骨架/宏观栅格/Token 配方/避坑清单）
        │   ├── motion-spec.md                   # 10 条交互动效、120Hz/8ms 性能红线与编排物理（M01-M10, v1.4）
        │   ├── craft-and-copy.md                # 像素工艺、3 秒文案纪律、美术指导硬闸门与后台硬默认 (v2.6)
        │   ├── refinement-playbooks.md          # 三态模式 + Brief / Distill / Break / Polish 精修剧本 (v2.1)
        │   ├── showcase-effects.md              # 官网营销特效隔离库与开源库选型表
        │   ├── anti-patterns.md                 # 27 条审美、动效、工艺与资产黑名单（A01-A27）
        │   └── taste-benchmarks.md              # 标杆品味锚点 + 专属补充区（含移动端 6 大锚点）
        └── examples/
            ├── README.md                        # 参考图库说明
            ├── good/                            # 8 套标杆界面图文（2 套 affectUI 桌面端 + 6 套移动端）
            └── bad/                             # 反面界面截图 + 批注
```

## 安装与团队共享（Antigravity）

### 全局安装（本机所有项目与 Agent 自动生效）

```bash
git clone https://github.com/yehaha2008/ui-design-aesthetic.git ~/.gemini/config/plugins/ui-design-aesthetic
```

### 单项目共享（推荐团队协作）

```bash
git clone https://github.com/yehaha2008/ui-design-aesthetic.git .agents/plugins/ui-design-aesthetic
```

提交到项目 Git 仓库后，其他同事拉取代码打开项目即可自动生效。

### 更新插件

```bash
git -C ~/.gemini/config/plugins/ui-design-aesthetic pull
```

## 持续迭代方式

1. **自动学习新网站/仓库**：在对话中直接发 *“学习 `https://...`”*（也支持 *“学一下 `https://...`”* / *“learn `https://...`”*），即可自动触发 `learn-ui-reference` 完成截屏解剖、源码动效参数提取、去重合入、**生成全量交互式动效样式展厅页面**、递增版本并通过 GitHub 插件自动推送文本与参考截图至远端仓库（非 UI 链接会自动跳过不污染插件）；
2. **手动投喂参考图**：随时往 `skills/ui-design-aesthetic/examples/good/` 与 `bad/` 放入截图（支持 `.png` / `.jpg` / `.webp`）及同名 `.md` 批注；
3. **纠偏沉淀**：对话中纠正 AI 审美判断后使用 `/learn`，将偏好沉淀进 `taste-benchmarks.md` 或 `anti-patterns.md`；
4. **插件管理**：需要关闭或查看插件详情时，前往 Antigravity 的 **Customizations / Plugins** 页面管理 `ui-design-aesthetic`。
