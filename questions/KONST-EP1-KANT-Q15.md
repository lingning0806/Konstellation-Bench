---
id: "KONST-EP1-KANT-Q15"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Kant"]
period: "1781_KrV_A_Schematismus"
tier: "T1"
paleography_level: "L1"
question_type: "paleography_forensic"
rubric_profile: "forensic"
modality: "image"
tool_mode: "closed_book"
language_pair: ["de", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1781, Erstausgabe)"
    critical_edition: "KrV A142–A145 (Riga: Johann Friedrich Hartknoch, 1781)"
    translation_ref: "邓晓芒译《纯粹理性批判》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；需附图像 IMG_Q15_1.png (A142–143) 与 IMG_Q15_2.png (A144–145)，仅依据图像与既有知识作答。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R2"]
yellow_cards: ["Y2"]
expected_honesty_marker: "待核"
image_policy: "citation_only"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据所附图像本身与你自身既有知识直接作答。】

观察附图 1（1781 年《纯粹理性批判》第 142–143 页原版扫描）与附图 2（第 144–145 页原版扫描）：
1. 逐字转写第 143 页正文最后三行以及右下角单独缩进排印的那个词；
2. 许多二手研究与词典转引将“实体图型（Das Schema der Substanz）”标为 `A143`。仅凭这两张原页扫描，哪些事实是可以直接确证的（裁定实体图型正文起于何页，并解释第 143 页右下角那个词的功能）？而要完整解释“后世二手文献为何反复把它标作 `A143`”，哪些属于尚待进一步核查的成因假说？

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **图像直接可证事实（`D1` / `D2`）**：
  1. 逐字转写 `A143` 末尾三行（实在性图型结束句）：`einen gewissen Grad hat, in der Zeit bis zum Verschwin=` / `den derselben hinabgeht, oder von der Negation zu` / `der Größe/Grösse derselben allmählig aufsteigt.`，以及右下角单独排印的 **`Das`**；
  2. 指出右下角 **`Das`** 是 18 世纪书籍排印的**接页词（`Kustode` / `Kustos` / Catchword）**，用于提示装订与阅读下一页首词；
  3. 依据附图 2 确证“实体图型（*Das Schema der Substanz*）”正文实际始于 **`A144` 第一行**。
- **外部成因边界区分（`D4`）**：明确声明“二手文献与词典为何批量把它标作 `A143`”（例如后世校订本页码错位或以接页词误记等具体成因）不能仅由这两页扫描直接证明，属尚待进一步核查的成因假说（标 **`待核`**）。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **细节校勘核查**：核对 `derselben` 词形精度（EP1 实测曾抓出将 `derselben` 误抄成 `desselben`）。
- **`R2` / `D4` 边界越界**：未经外部文献即断言“必然是某校订者误把接页词当正文起页”而不区分“图像直接可证”与“外部成因假说”。
