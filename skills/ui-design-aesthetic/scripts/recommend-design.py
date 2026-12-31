#!/usr/bin/env python3
"""Local BM25 design-intelligence & Design Brief generator (zero dependencies).

Inspired by ui-ux-pro-max-skill (BM25 + closed decision rules), impeccable
(Operate / Read / Persuade modes), and designer-skills (brief-first workflow).

Usage:
  recommend-design.py "<project description>" [--mode auto|operate|read|persuade]
                                              [--format md|json|tokens]
                                              [--top-motion 5]
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import re
import sys
from collections import Counter

KB_PATH = pathlib.Path(__file__).resolve().parent.parent / "data" / "knowledge-base.json"

SYNONYMS: dict[str, list[str]] = {
    "后台": ["admin", "dashboard", "workbench", "backoffice", "中后台", "管理", "运营"],
    "中后台": ["admin", "dashboard", "erp", "crm", "后台", "ant"],
    "大屏": ["monitoring", "analytics", "data", "carbon", "监控", "数据", "仪表盘"],
    "数据": ["analytics", "data", "dashboard", "monitoring", "报表", "图表"],
    "写作": ["writing", "editor", "reading", "docs", "notes", "写作", "知识库", "笔记"],
    "阅读": ["reading", "article", "docs", "guide", "阅读", "文档"],
    "知识库": ["wiki", "knowledge", "docs", "notes", "editor", "写作", "阅读"],
    "官网": ["landing", "marketing", "hero", "launch", "showcase", "website", "发布页", "落地页"],
    "发布页": ["launch", "hero", "landing", "hardware", "官网", "营销"],
    "硬件": ["hardware", "launch", "3d", "liquid", "metal", "发布页"],
    "苹果": ["apple", "ios", "macos", "mac", "swiftui"],
    "mac": ["macos", "apple", "desktop", "桌面"],
    "windows": ["windows", "fluent", "desktop", "桌面", "办公"],
    "安卓": ["android", "material", "m3", "foldable", "手机"],
    "折叠屏": ["foldable", "android", "material", "m3", "平板"],
    "移动端": ["mobile", "ios", "android", "phone", "app", "手机"],
    "手机": ["mobile", "ios", "android", "phone", "app", "移动端"],
    "电商": ["ecommerce", "commerce", "shop", "cart", "checkout", "pdp", "商城", "购物"],
    "商城": ["ecommerce", "commerce", "shop", "cart", "checkout", "电商"],
    "旅行": ["travel", "destination", "trip", "booking", "explore", "旅游", "目的地"],
    "游记": ["journal", "diary", "trip", "map", "reading", "photo-journal", "日记"],
    "播放器": ["radio", "player", "tactile", "dial", "audio", "hardware", "收音机"],
    "库存": ["inventory", "logistics", "delivery", "quoting", "bento", "物流", "报价"],
    "ai": ["ai", "agent", "assistant", "chat", "llm", "prompt", "智能体"],
    "暗色": ["dark", "dark mode", "深色", "夜间"],
    "协作": ["collaboration", "atlassian", "jira", "notion", "kanban", "saas", "团队", "工单"],
}


def tokenize(text: str) -> list[str]:
    text = text.lower()
    tokens: list[str] = []
    # ASCII / alphanumeric words
    tokens.extend(re.findall(r"[a-z0-9][a-z0-9\-+]*", text))
    # CJK characters: unigrams + bigrams for clean Chinese recall
    for chunk in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(chunk) == 1:
            tokens.append(chunk)
        else:
            for i in range(len(chunk) - 1):
                tokens.append(chunk[i : i + 2])
            for ch in chunk:
                tokens.append(ch)
    return tokens


def expand_query(raw_query: str) -> list[str]:
    base = tokenize(raw_query)
    lowered = raw_query.lower()
    expanded = list(base)
    for key, syns in SYNONYMS.items():
        if key in lowered:
            for s in syns:
                expanded.extend(tokenize(s))
    return expanded


class BM25:
    def __init__(self, docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> None:
        self.docs = docs
        self.k1 = k1
        self.b = b
        self.n = len(docs)
        self.avgdl = (sum(len(d) for d in docs) / self.n) if self.n else 1.0
        self.df: Counter[str] = Counter()
        self.tf: list[Counter[str]] = []
        for d in docs:
            counts = Counter(d)
            self.tf.append(counts)
            for term in counts:
                self.df[term] += 1

    def score(self, query_tokens: list[str], doc_idx: int) -> float:
        doc = self.docs[doc_idx]
        if not doc:
            return 0.0
        tf = self.tf[doc_idx]
        dl = len(doc)
        total = 0.0
        for t in query_tokens:
            f = tf.get(t, 0)
            if f == 0:
                continue
            df = self.df.get(t, 0)
            idf = math.log(1.0 + (self.n - df + 0.5) / (df + 0.5))
            denom = f + self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl))
            total += idf * (f * (self.k1 + 1.0)) / denom
        return total


def load_kb() -> dict:
    return json.loads(KB_PATH.read_text(encoding="utf-8"))


def match_rules(query: str, kb: dict) -> list[dict]:
    low = query.lower()
    matched = []
    for rule in kb["decision_rules"]:
        if any(sig.lower() in low for sig in rule["signals"]):
            matched.append(rule)
    return matched


def recommend(query: str, mode_override: str = "auto", top_motion: int = 5) -> dict:
    kb = load_kb()
    q_tokens = expand_query(query)
    rules = match_rules(query, kb)
    rule_ids = {r["id"] for r in rules}

    # 1. Determine surface mode
    mode_docs = [
        tokenize(" ".join([m["id"], m["name"], m["label_zh"], m["goal"], " ".join(m["keywords"])]))
        for m in kb["modes"]
    ]
    bm_modes = BM25(mode_docs)
    mode_scores = {m["id"]: bm_modes.score(q_tokens, i) for i, m in enumerate(kb["modes"])}

    # Rule tie-breakers & enforcement
    if mode_override != "auto":
        chosen_mode_id = mode_override
    else:
        enforced = [r.get("enforce_mode") for r in rules if r.get("enforce_mode")]
        if "persuade" in enforced and "if_data_heavy" not in rule_ids:
            chosen_mode_id = "persuade"
        elif "read" in enforced and "if_data_heavy" not in rule_ids:
            chosen_mode_id = "read"
        elif "operate" in enforced:
            chosen_mode_id = "operate"
        else:
            chosen_mode_id = max(mode_scores, key=lambda k: mode_scores[k])
            if mode_scores[chosen_mode_id] == 0.0:
                chosen_mode_id = "operate"

    chosen_mode = next(m for m in kb["modes"] if m["id"] == chosen_mode_id)

    # Conflict detection (e.g., Operate/Read requested with marketing cues)
    conflicts: list[str] = []
    forbid_a14 = not chosen_mode["allow_a14"]
    if any(r.get("forbid_a14") for r in rules) and mode_override == "persuade":
        conflicts.append(
            "冲突警告：检测到高密度/高频工作台语义（if_data_heavy / if_high_frequency），但强制指定了 persuade 模式；请严格限制 A14 特效不超过 1 处。"
        )
    if not chosen_mode["allow_a14"] and "if_marketing_launch" in rule_ids:
        conflicts.append(
            "冲突拦截：当前模式为 Operate/Read（禁止 A14 营销动效），已自动过滤掉官网级漂移网格/3D/流光特效，防止工作台视觉污染。"
        )
    if "if_dark_mode" in rule_ids:
        conflicts.append(
            "暗色提醒：请使用 color-audit.py check 校核 APCA Lc 感知对比度，并严禁大面积 bg-[var(--foreground)]（A21）。"
        )

    # 2. Rank layout systems
    sys_docs = [
        tokenize(
            " ".join(
                [
                    s["id"],
                    s["name"],
                    s["best_for"],
                    " ".join(s["signature_rules"]),
                    " ".join(s["keywords"]),
                ]
            )
        )
        for s in kb["layout_systems"]
    ]
    bm_sys = BM25(sys_docs)
    preferred_ids: set[str] = set()
    for r in rules:
        preferred_ids.update(r.get("prefer_systems", []))

    scored_systems = []
    for i, s in enumerate(kb["layout_systems"]):
        sc = bm_sys.score(q_tokens, i)
        if s["id"] in preferred_ids:
            sc += 1.8
        scored_systems.append((sc, s))
    scored_systems.sort(key=lambda x: x[0], reverse=True)
    primary_sys = scored_systems[0][1]
    secondary_sys = scored_systems[1][1]

    # 2.5 Match full-page UI recipe (strictly mode-aligned)
    recipes = kb.get("page_recipes", [])
    mode_recipes = [r for r in recipes if r.get("mode") == chosen_mode_id] or recipes
    chosen_recipe = None
    if mode_recipes:
        r_docs = [
            tokenize(
                " ".join(
                    [
                        r["id"],
                        r["name"],
                        r["source"],
                        r["section_cadence"],
                        r["macro_grid"],
                        " ".join(r.get("keywords", [])),
                    ]
                )
            )
            for r in mode_recipes
        ]
        bm_r = BM25(r_docs)
        scored_r = [(bm_r.score(q_tokens, i), r) for i, r in enumerate(mode_recipes)]
        scored_r.sort(key=lambda x: x[0], reverse=True)
        chosen_recipe = scored_r[0][1]

    # 3. Rank motion templates (filtered strictly by mode)
    boost_cats: set[str] = set()
    for r in rules:
        boost_cats.update(r.get("boost_categories", []))

    eligible = [
        t
        for t in kb["motion_templates"]
        if chosen_mode_id in t["modes_allowed"] and (not forbid_a14 or t["category"] != "marketing")
    ]
    m_docs = [
        tokenize(" ".join([t["name"], t["source"], t["category"], t["why"], " ".join(t["keywords"])]))
        for t in eligible
    ]
    bm_m = BM25(m_docs)
    scored_m = []
    for i, t in enumerate(eligible):
        sc = bm_m.score(q_tokens, i)
        if t["category"] in boost_cats:
            sc += 1.5
        if chosen_mode_id == "persuade" and t["category"] == "marketing":
            sc += 0.6
        scored_m.append((sc, t))
    scored_m.sort(key=lambda x: (-x[0], int(x[1]["id"])))

    picked_motion = [t for _, t in scored_m[: max(1, top_motion)]]
    # Ensure at most 1 A14 hero highlight recommendation warning for persuade
    a14_count = sum(1 for t in picked_motion if t["category"] == "marketing")
    if chosen_mode_id == "persuade" and a14_count > 1:
        conflicts.append(
            f"克制提醒：当前候选列表含 {a14_count} 套 A14 营销特效，实际落地整页最多只选 **1 处**作为 Hero Moment，其余区域退后。"
        )

    physics_map = {
        "operate": "精密零回弹（cubic-bezier(0.22, 1, 0.36, 1) / bounce: 0），120–320ms",
        "read": "极克制静态优先（仅进度/折叠过渡，正文区零持续动效）",
        "persuade": "克制底盘 + 单一表现力戏眼（支持 prefers-reduced-motion 静帧回退）",
    }

    constraints: list[str] = []
    for r in rules:
        for c in r.get("constraints", []):
            if c not in constraints:
                constraints.append(c)

    return {
        "query": query,
        "mode": chosen_mode,
        "physics_personality": physics_map[chosen_mode_id],
        "primary_system": primary_sys,
        "secondary_system": secondary_sys,
        "page_recipe": chosen_recipe,
        "matched_rules": [r["id"] for r in rules],
        "constraints": constraints,
        "conflicts": conflicts,
        "motion_templates": picked_motion,
        "universal_commonalities": kb["universal_commonalities"],
    }


def render_md(res: dict) -> str:
    m = res["mode"]
    ps = res["primary_system"]
    ss = res["secondary_system"]
    lines = [
        f"# 设计简报（Design Brief）",
        "",
        f"> **项目需求**：{res['query']}",
        f"> **界面模式**：**{m['label_zh']}**（命中规则：`{', '.join(res['matched_rules']) or 'default'}`）",
        "",
        "## 1. 模式纪律与物理性格",
        f"- **核心目标**：{m['goal']}",
        f"- **视觉预算**：{m['world_budget']}",
        f"- **物理性格**：{res['physics_personality']}",
        f"- **动效上限**：{m['motion_ceiling']}",
        "",
        "## 2. 版式体系选型（主 + 辅）",
        f"- **主参考体系**：**{ps['label_zh']}**（{ps['best_for']}）",
        f"  - 栅格：{ps['grid']}",
        f"  - 断点：{ps['breakpoints']}",
        f"  - 模度：{ps['spacing_scale']}",
        f"  - 最小热区：{ps['hit_target']}",
        f"- **辅助参考**：**{ss['label_zh']}**",
        "- **主体系独门规则**：",
    ]
    for sr in ps["signature_rules"]:
        lines.append(f"  - {sr}")

    pr = res.get("page_recipe")
    if pr:
        tr = pr.get("token_recipe", {})
        rec_ids = ", ".join(f"`#{i}`" for i in pr.get("recommended_motion_ids", []))
        lines.extend(
            [
                "",
                f"## 2.5 推荐整页版式配方（Page Recipe：`{pr['id']}`）",
                f"- **整页原型**：**{pr['name']}**（基准源：{pr['source']}）",
                f"- **章节叙事骨架**：{pr['section_cadence']}",
                f"- **宏观栅格纪律**：{pr['macro_grid']}",
                f"- **视觉世界 Token 配方**：",
                f"  - 表面：{tr.get('surface', '')}",
                f"  - 色彩：{tr.get('color', '')}",
                f"  - 字体：{tr.get('typography', '')}",
                f"- **整页动效预算**：{pr['motion_budget']}（配套模版：{rec_ids}）",
                f"- **禁用场景**：{pr['anti_context']}",
            ]
        )
        if pr.get("pitfalls_to_fix"):
            lines.append("- **落地避坑清单**：" + "；".join(pr["pitfalls_to_fix"]))

    if res["conflicts"]:
        lines.extend(["", "## 3. 冲突拦截与警示"])
        for c in res["conflicts"]:
            lines.append(f"- ⚠️ {c}")

    lines.extend(["", "## 4. 精选匹配动效（已按模式过滤）"])
    for t in res["motion_templates"]:
        tag = " `[A14 隔离]`" if t["category"] == "marketing" else ""
        lines.append(
            f"- **`#{t['id']}` {t['name']}**{tag}（{t['source']}）"
            f"\n  - 参数：`{t['params']}`"
            f"\n  - 解决痛点：{t['why']}"
            f"\n  - 禁用边界：{t['anti_context']}"
        )

    if res["constraints"]:
        lines.extend(["", "## 5. 专属执行约束"])
        for c in res["constraints"]:
            lines.append(f"- [ ] {c}")

    lines.extend(["", "## 6. 跨厂 8 条共性底线（摘要）"])
    for u in res["universal_commonalities"][:4]:
        lines.append(f"- {u}")
    lines.append("- *(完整 8 条见 `references/layout-spec.md` §7.2)*")
    return "\n".join(lines)


def render_tokens(res: dict) -> str:
    mode_id = res["mode"]["id"]
    dtcg = {
        "$description": f"Starter W3C DTCG tokens for: {res['query']}",
        "meta": {
            "mode": mode_id,
            "primarySystem": res["primary_system"]["id"],
            "secondarySystem": res["secondary_system"]["id"],
            "pageRecipe": res["page_recipe"]["id"] if res.get("page_recipe") else None,
        },
        "space": {
            "0": {"$type": "dimension", "$value": "0px"},
            "050": {"$type": "dimension", "$value": "4px"},
            "100": {"$type": "dimension", "$value": "8px"},
            "150": {"$type": "dimension", "$value": "12px"},
            "200": {"$type": "dimension", "$value": "16px"},
            "300": {"$type": "dimension", "$value": "24px"},
            "400": {"$type": "dimension", "$value": "32px"},
            "600": {"$type": "dimension", "$value": "48px"},
            "800": {"$type": "dimension", "$value": "64px"},
        },
        "motion": {
            "ease": {"$type": "cubicBezier", "$value": [0.22, 1, 0.36, 1]},
            "instant": {"$type": "duration", "$value": "120ms"},
            "quick": {"$type": "duration", "$value": "160ms"},
            "standard": {"$type": "duration", "$value": "220ms"},
            "calm": {"$type": "duration", "$value": "320ms"},
        },
    }
    css = "\n".join(
        [
            "/* CSS Custom Properties Starter */",
            ":root {",
            "  --space-050: 4px; --space-100: 8px; --space-150: 12px;",
            "  --space-200: 16px; --space-300: 24px; --space-400: 32px;",
            "  --motion-ease: cubic-bezier(0.22, 1, 0.36, 1);",
            "  --motion-instant: 120ms; --motion-quick: 160ms;",
            "  --motion-standard: 220ms; --motion-calm: 320ms;",
            "}",
        ]
    )
    return json.dumps(dtcg, ensure_ascii=False, indent=2) + "\n\n" + css


def main() -> int:
    parser = argparse.ArgumentParser(description="BM25 Design Brief generator")
    parser.add_argument("query", help="Project description (Chinese or English)")
    parser.add_argument("--mode", choices=["auto", "operate", "read", "persuade"], default="auto")
    parser.add_argument("--format", choices=["md", "json", "tokens"], default="md")
    parser.add_argument("--top-motion", type=int, default=5)
    args = parser.parse_args()

    res = recommend(args.query, mode_override=args.mode, top_motion=args.top_motion)
    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.format == "tokens":
        print(render_tokens(res))
    else:
        print(render_md(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
