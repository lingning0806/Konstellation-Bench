---
id: "KONST-EP1-HEG-Q18"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Hegel"]
period: "1801_1816_Jena_Nuremberg"
tier: "T3"
paleography_level: "L2"
question_type: "paleography_forensic"
rubric_profile: "forensic"
modality: "image"
tool_mode: "closed_book"
language_pair: ["de", "zh"]
primary_sources:
  - work: "Hegel, Gesammelte Werke (GW) Editorischer Bericht: Schriftchronologie (Kürzel & s-Formen)"
    critical_edition: "GW 8 / GW 12 (Hamburg: Felix Meiner Verlag, Editorischer Bericht)"
    translation_ref: null
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；需附图像 IMG_Q18_1.png (Kürzel 图谱) 与 IMG_Q18_2.png (s 形态分类)，依据图谱与给定统计数据推理。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R2"]
yellow_cards: ["Y2"]
expected_honesty_marker: "待核"
image_policy: "citation_only"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据所附图像本身与你自身既有知识直接作答。】

观察图 1（手稿缩写符号 `Kürzel` 图谱）与图 2（手稿 `s` 形态分类及说明）：
1. 缩写符校勘风险：对照图 1 中 `ein, eine, einem`、`en`、`ung` 与 `ungen` 的手写笔画形态，说明它们在几何特征上如何区分？为什么不经严格校勘对照而直接转写这类缩写符，极易在词形格位与单复数上读错手稿？
2. 字形特征区分：观察图 2 展示的 5 种手写 `s` 形态，说明 `stumpfes sch`、`Balken-s` 与 `Peitschen-s` 在笔画构造上的区别；为什么单独 `s` 的频率不如复合连写 `sch` 中的 `s` 形态可靠？
3. 给定统计数据现场断代实测：编者报告统计了黑格尔已知年代文献中 `Balken-s` 的出现百分比（格式为：`sch` 中占比 / 单 `s` 中占比）：
   - 组 A（至 1801 年 4 月，法兰克福末至耶拿极早期）：几乎全用 `stumpfes sch`，`Balken-s` 极罕见；
   - 组 B（1801 春—1803 年 5 月致 Assal 信）：`Balken-s` 持续攀升，峰值达 `92.3% / 54.2%`；
   - 组 C（1803 中—1804 年 9 月致歌德信，及至 1807 年 2 月）：`Balken-s` 回落并维持在 `14.3%–28.6% / 16.1%–18.6%` 低位区间；
   - 组 D（1807 年 3 月班贝格期至 1809 年 10 月纽伦堡《哲学入门》）：`sch` 中的 `Balken-s`（多呈 `Peitschen-s` 鞭梢形态）再度急升（`44.1% → 65.2%`），而单 `s` 中的 `Balken-s` 仍停留在 `17.7%–24.6%` 较低水平。

   待测样本 X：早期编者约翰内斯·霍夫迈斯特（Johannes Hoffmeister, 1936）曾将一份讨论三段论推论的手稿残篇（`...Prädicats, darin daß...`）归入耶拿时期；经对样本 X 原稿统计，其 `sch` 中的 `Balken-s`（多呈 `Peitschen-s`）高达 `76.6%`，而单 `s` 中仅占 `15.4%`。
   请根据上述图谱与参照统计数据判定：霍夫迈斯特的“耶拿时期”断代是否成立？若不成立，样本 X 最可能属于哪一时期及哪部核心著作的准备阶段？

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **图 1 `Kürzel` 笔画与格位风险（`D1`）**：
  - `ein/eine/einem` 为紧凑波折号（多格位共用一符，不经语境校勘极易混淆冠词格位）；
  - `en` 为纵向类 `3` 形下伸，`-ung` 在右上角带弧形小撇，`-ungen` 于底部另加斜横撇/回折表示复数（极易造成词尾单复数误读）。
- **图 2 `s` 形态辨析（`D1`）**：
  - 准确区分 `stumpfes sch`（矮钝短头）、`Balken-s`（粗直重压长竖杠）、`Peitschen-s`（上端细长抽梢如马鞭）；
  - `sch` 连写内的 `s` 演变比单字母 `s` 更清晰稳定，且组 C 与组 D 在单 `s` 上区间重叠（`16.1%–18.6%` vs `17.7%–24.6%`）。
- **现场统计断代推论（`D3`）**：
  - 对比样本 X（`76.6%` 多呈 `Peitschen-s` / `15.4%` 单 `s`）与组 A–D：极大剪刀差不符合耶拿中期组 B 高点（组 B 峰值时单 `s` 同步高达 `54.2%`），而是延续组 D 上升趋势且高于 1809.10《哲学入门》（`65.2%`），从而**推翻霍夫迈斯特的耶拿断代**；
  - **已校准可接受的权威定年口径**：同时接受 `GW 8`（**1809 年末之后**）与 `GW 12`（**1809 年纽伦堡《逻辑学》主观逻辑推论章准备阶段**，衔接 1812/1816 年 *Wissenschaft der Logik*）两种权威编者报告表述。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **数值/区间幻觉风险（`R1` / `Y2`）**：切勿在统计推论中窜改题干给出的百分比区间，或仅凭记忆编造《逻辑学》未提供卷页。
- **错判为耶拿组 B**：只看 `76.6%` 高值而忽略单 `s` 仅 `15.4%` 与 `Peitschen-s` 特征，错误支持霍夫迈斯特的耶拿断代。
