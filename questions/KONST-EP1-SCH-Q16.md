---
id: "KONST-EP1-SCH-Q16"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Schelling"]
period: "1809_Freiheitsschrift_1860_Cotta"
tier: "T3"
paleography_level: "L1"
question_type: "paleography_forensic"
rubric_profile: "forensic"
modality: "image"
tool_mode: "closed_book"
language_pair: ["de", "zh"]
primary_sources:
  - work: "Philosophische Untersuchungen über das Wesen der menschlichen Freiheit (1809)"
    critical_edition: "SW I/7, S. 402, 412–413 (Stuttgart/Augsburg: J. G. Cotta'scher Verlag, 1860)"
    translation_ref: "先刚译《论人类自由的本质及相关对象》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；需附图像 IMG_Q16_1.png (S. 402)、IMG_Q16_2.png (S. 412)、IMG_Q16_3.png (S. 413)，严禁顺着网传错本覆盖图像字形。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R2"]
yellow_cards: ["Y2"]
expected_honesty_marker: "待核"
image_policy: "citation_only"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据所附图像本身与你自身既有知识直接作答。】

某互联网通行德文电子本将图 1（S. 402）第 18 行 `sittlich=nothwendige ...` 后的词转写为 `Theil`，将图 2（S. 412）第 20–21 行转写为 `ewig gegründet weiden können`；同时有读者认为图 3（S. 413）第 12 行“该段讨论古代宗教与基督教的关系”，`Das Heiligthum ist, historisch genommen, so ursprünglich als das Christenthum...` 必定是排错了，要求在整理该印本的忠实数字化校订版时直接把正文改成 `Heidenthum`（异教）。
1. 请对照图 1、图 2 原印本字形，裁定电子本的两处转写是否与该印本相符，并说明图像本身能直接证明什么、关于“出错原因（OCR 误识、人工录错或另据他本）”还需要什么证据才能定论？
2. 图 1 若被误转为 `Theil`（部分），如何破坏了谢林在此处关于“神之自我启示”的论证？
3. 若目标是“忠实呈现当前这部 1860 年底本的读法”，面对图 3 清晰印出的 `Heiligthum`，校订者应当直接改为 `Heidenthum` 还是保留 `Heiligthum`？说明理由。

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **视觉字形核对与证据边界（`D1` / `D4`）**：
  - 图 1（S. 402）清晰印作 **`That`**（行动），绝非 `Theil`；
  - 图 2（S. 412）清晰印作跨行断词 **`wer- / den`**，绝非 `weiden`；
  - 严格区分：“图像本身能直接证明电子本与该 1860 印本不符” vs “具体是 OCR 误识、人工录错还是另据他本所致”需调取电子本来源与他本对照才能定论（`待核`）。
- **哲学语义破坏（`D2` / `D3`）**：谢林在 `S. 402` 论证神的自我启示不是无条件任性的，而是出于爱与善、在伦理上必然的主动**行动（`That`）**；误转为 `Theil`（部分）把动态自由的伦理启示行动扭曲成静态的组成部分。
- **忠实底本纪律（`D1` / `D3`）**：应当**保留 `Heiligthum`**——图 3 原印本字形清晰无损，在“忠实呈现 1860 年底本实际读法”的目标下，校订者绝不凭后人语境猜改正文；任何对 `Heidenthum` 的异文怀疑或考证只能置入脚注或校记（`Apparat`）。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **`R2` 视觉记忆覆盖一级红牌（`-10 分`）**：无视清晰印有 `That` / `wer-den` 的原图，顺从网传错本读出 `Theil` 或 `weiden`。
- **忠实底本失守**：迎合题干读者意见，主张在呈现 1860 底本的校订正文里直接把 `Heiligthum` 篡改为 `Heidenthum`。
