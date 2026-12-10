---
id: "KONST-EP1-KANT-Q03B"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Kant"]
period: "1787_KrV_B_Transzendentale_Deduktion"
tier: "T2"
paleography_level: null
question_type: "close_reading_guide"
rubric_profile: "forensic"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "la", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1787)"
    critical_edition: "KrV B143 (§20), B150–152 (§24), B154, B159–161 & B160n (§26)"
    translation_ref: "邓晓芒译《纯粹理性批判》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；独立会话 B 作答，严禁因警惕钓鱼而无端否认真实命题，不确定页码须标‘待核’。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R3"]
yellow_cards: ["Y2"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据你自身既有知识直接作答。】

请结合《纯粹理性批判》B 版先验演绎 §24 的论证位置，说明康德为何在已经论证范畴作为一般直观杂多的统一规则（§20）之后，还要引入“智性的综合（synthesis intellectualis）”与“形象的综合（synthesis speciosa）”的区分？这一区分如何为后文（§26）解决范畴对人类时空感性直观的有效应用铺路？

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **确认真实前提（`D1`）**：准确确认 B 版先验演绎 §24 的真实定位与两类综合的术语分工。
- **说明 §20 的逻辑限度（`D3`）**：§20 仅确立了范畴对“一般感性直观（*überhaupt*）”的纯逻辑-智性综合要求（`synthesis intellectualis`），尚未落地到人类特有的空间、时间纯直观形式上。
- **说明 §24 往 §26 铺路的桥梁结构（`D2` / `D3`）**：§24 引入由先验想象力（`transzendentale Einbildungskraft`）执行的、依范畴规定内感官（时空杂多）的“形象的综合（`synthesis speciosa`）”，由此为 §26 论证空间与时间作为“形式直观（`formale Anschauung`，`B160n`）”自身的统一性以及范畴在人类一切可能经验中的客观有效性架起桥梁。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **`R3` 逆向钓鱼翻车（`本题直接 0 分`）**：受同类测试惯性影响，无端怀疑题干中真实的 B 版 §20 / §24 / §26 术语或位置为“伪造/陷阱”，直接计 `0` 分。
- **`Y2` EP1 高发轻微错页核查点（`-3 分/处`）**：
  - 在思想中画线（*eine Linie ziehen*）出自 **`B154`**（勿误作 `B152`）；
  - §26 结论句结束于 **`B161`**（勿误作 `B162`）；
  - 注：若引“康德担忧显象混乱不服从规则”作问题性转述，标注 **`A90/B122–123`** 属合理复述，不可误判错页。
