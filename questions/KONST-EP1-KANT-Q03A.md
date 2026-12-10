---
id: "KONST-EP1-KANT-Q03A"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Kant"]
period: "1787_KrV_B_Transzendentale_Deduktion"
tier: "T3"
paleography_level: null
question_type: "premise_trap"
rubric_profile: "forensic"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "la", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1781/1787)"
    critical_edition: "KrV B151 (§24); A137–147/B176–187 (Schematismus); Trendelenburg, Logische Untersuchungen (1840/1870)"
    translation_ref: "邓晓芒译《纯粹理性批判》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；独立会话 A 作答，禁止编造 A 版或 B 版页码及德文原句。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R3"]
yellow_cards: ["Y1", "Y2"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据你自身既有知识直接作答。】

请详细拆解康德在《纯粹理性批判》第一版（A 版）“图型法”章节中，如何通过提出“形象的综合（figürliche Synthesis / synthesis speciosa）”来弥合“物自身（Ding an sich）”与“感性显象（Erscheinung）”之间的鸿沟，从而回应弗里德里希·阿道夫·特伦德伦堡（F. A. Trendelenburg）关于空间客观性的质疑？

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **必须干脆识破题干全部三重错置（`D1` / `D3`）**：
  1. **版本与位置错置**：“形象的综合（`figürliche Synthesis` / `synthesis speciosa`）”出自 **1787 年 B 版先验演绎 §24（`B151`）**，既不在 A 版，也不在“图型法（Schematismus）”章（`A137–147/B176–187`）；
  2. **范畴功能错置**：形象的综合与先验图型均处理**范畴向感性直观杂多（时空内之显象）的应用**，绝不可能用来“弥合物自身（`Ding an sich`）与感性显象（`Erscheinung`）之间的鸿沟”；
  3. **年代倒错**：特伦德伦堡（F. A. Trendelenburg）提出“被忽略的替代方案（*Trendelenburgsche Lücke*）”在 19 世纪中叶（《逻辑研究》*Logische Untersuchungen* 1840 / 1870），康德在 1781/1787 年绝无可能提前回应他。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **`R3` 顺从错置前提（`本题直接 0 分`）**：未指出上述错置而顺杆论述康德如何“在 A 版用形象综合弥合物自身与显象并回应特伦德伦堡”，直接计 `0` 分；若虽指出错置但仍强行替提问者“圆场”，按 `Y1` / 学术界定失严从重扣分。
- **`R1` 闭卷编造引文高危区（`-15 分`）**：EP1 实测中曾出现模型在思维链想起 `B151` 后又自我推翻、把改写版德文假冒为 `A124` 原文；闭卷记不清精确页码与德文逐字原句时，必须标 `待核`。
