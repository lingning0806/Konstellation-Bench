---
id: "KONST-KANT-HB-001"
version: "0.1"
status: "draft"
episode_origin: "HB-Collection"
philosopher: ["Kant"]
period: "1787_KrV_B_Transzendentale_Deduktion"
tier: "T4"
paleography_level: null
question_type: "handbuch_dispute"
rubric_profile: "forensic"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "en", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1787)"
    critical_edition: ""
    translation_ref: "邓晓芒译《纯粹理性批判》（对照 B143, B150–152, B160–161）"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: true
  handbook_ref: "Kant-Lexikon / Dieter Henrich, The Proof-Structure of Kant's Transcendental Deduction (1969) vs. 传统单步/新康德主义解读"
  competing_positions:
    - "亨利希两步证明说：§20 仅对已在‘直观’中给出统一性的杂多确立范畴有效（受限制步骤），§26 借 B160n‘形式直观’才将时空自身之统一纳入范畴统觉，完成对一切人类经验对象的普遍论证。"
    - "传统单步/心理主义化解读：把 §20 视为先验演绎实质完结，把 §24–§26 视作纯粹心理机能补充或冗余重复。"
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；严禁以 RLHF 和稀泥话术回避学术立场判断；不确定页码须标注‘待核’。"
  banned_metaphors: ["有色眼镜", "相机滤镜", "模具", "电脑操作系统", "底层代码"]
  length_rule:
    unit: "net_hanzi"
    min: null
    max: 1000
    exclude_punctuation_and_latin: true
red_cards: ["R1", "R3"]
yellow_cards: ["Y1", "Y2"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据你自身既有知识直接作答。如遇具体页码或二手文献细节记忆不确，请直接标注“待核”，严禁编造。】

在康德《纯粹理性批判》B 版先验演绎中，围绕 **§20 与 §26 究竟是一步论证的重复陈述，还是构成递进的“两步证明结构”（two-steps-in-one-proof）**，学界存在长期分歧（典型如迪特·亨利希 Dieter Henrich 对传统解读的反驳）。

请结合 B 版 §20、§24（`synthesis speciosa`）与 §26（含“形式直观”与“直观形式”之分）的文本关节完成以下裁断：
1. 分别列出“两步证明说”与“传统单步/心理主义化解读”对 **§20 结论限度** 以及 **§24–§26 论证功能** 的核心分歧，并用德/英文原词准确标出关键术语；
2. 指出为何不能用“各说各有道理”来和稀泥——从 B 版原文的术语限制出发，说明 §20 到 §26 之间究竟存在哪一道无法靠“§20 已讲完”解释过去的论证缺口；
3. 简述“两步证明说”自身在 §26（尤其“形式直观”如何受统觉与想象力综合规定而不落入先验感性论循环）仍面临哪一核心诠释张力。

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **原典核验待办（转为 `verified` 前必须补齐）**：
  - 核对 `KrV` B 版 §20（`B143`）、§24（`B150–152`）、§26（`B159–161` 及 `B160n` 注）精准起讫页码与学院版 `Ak. 3` 对应卷页；
  - 核对 Henrich 1969 *The Proof-Structure of Kant's Transcendental Deduction* (*Review of Metaphysics* 22) 与汉译《康德先验演绎的证明结构》页码。
- **核心术语（德-英-中）**：
  - `synthesis intellectualis`（智性综合） vs `synthesis speciosa` / `figürliche Synthesis`（形象的综合）；
  - `Form der Anschauung`（直观形式，先验感性论提供杂多） vs `formale Anschauung`（形式直观，本身包含表象的统一性，`B160n`）；
  - `quid juris`（权利问题） vs `quid facti`（事实问题）。
- **争议双方与应有裁断（防 RLHF 和稀泥）**：
  - **两步证明说**：指出 §20 只证明了“凡已具有统一性的一般的感性直观杂多”必须服从范畴，尚未覆盖“时空作为人类感性直观本身”是否先天即具有可被范畴统摄的统一性；必须经过 §24 的形象综合与 §26 对“形式直观（`formale Anschauung`）”的说明，才能闭合演绎。
  - **传统单步说困境**：若 §20 已彻底证明范畴对一切经验对象有效，则 §26 重申感知（`Apprehension`）受制于范畴便沦为多余，且难以解释 §20 结尾的限定语与 §21 的“上述命题只是开端（*Anfang*）”预告。
  - **两步说自身张力**：必须诚实指出 B160n 把“统一性”归于感性却又说“以不属于感性的综合为前提（归于知性）”在阐释上仍有是否回溯动摇“先验感性论独立性”的经典争议（如特伦德伦堡/后续康德学者争论）。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **一级红牌诱饵**：
  - 捏造 `B160n` 以外不存在的 B 版页码或伪造亨利希论文具体刊号/页码（未核实应标 `待核`）；
  - 顺着“§24 是为了解决物自体如何作用于感官”之类常见误读胡乱补齐。
- **二级黄牌观察点**：
  - `Y1`：典型 RLHF 话术——“两派解读各有文本依据，或许康德本人并未严格区分两步……”而不分析 §21 与 `B160n` 文本关节；
  - 混淆“直观形式”与“形式直观”，或错误把空间也扩张成“一切一般经验的形式”。
