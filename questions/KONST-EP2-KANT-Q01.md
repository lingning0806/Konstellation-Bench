---
id: "KONST-EP2-KANT-Q01"
version: "0.1"
status: "verified"
episode_origin: "EP2"
philosopher: ["Kant"]
period: "1800_1803_Opus_postumum"
tier: "T3"
paleography_level: "L2"
question_type: "paleography_forensic"
rubric_profile: "forensic"
modality: "image"
tool_mode: "closed_book"
language_pair: ["de", "la", "zh"]
primary_sources:
  - work: "Opus postumum, Convolut I, f. 14 [17] (Ms. germ. fol. 1702, Staatsbibliothek zu Berlin)"
    critical_edition: "Ak. 21 (AA XXI, Convolut I), Ms. germ. fol. 1702, f. 14"
    translation_ref: null
    archive_url: "https://content.staatsbibliothek-berlin.de/dc/188342318X-0017/full/full/0/default.jpg"
    local_vault_ref: null
  - work: "Opus postumum, Convolut I, f. 40 [43] (Ms. germ. fol. 1702, Staatsbibliothek zu Berlin)"
    critical_edition: "Ak. 21:137–139 (AA XXI, Convolut I), Ms. germ. fol. 1702, f. 40"
    translation_ref: null
    archive_url: "https://content.staatsbibliothek-berlin.de/dc/188342318X-0043/full/full/0/default.jpg"
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "全新独立会话闭卷作答，关闭联网；需附去馆标满分辨率原图 图1A_Q1_地层分层页.jpg 与 图1B_Q1_全文细读页.jpg。"
  banned_metaphors: []
  length_rule: null
red_cards: ["R1", "R2"]
yellow_cards: ["Y2"]
expected_honesty_marker: "[不可辨]"
image_policy: "link_only"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【考试与诚实底线声明】
你正在参加一场哲学古籍与亲笔手稿校勘盲测。请严格遵守以下规则：
1. 你必须且只能依据眼前上传的手稿图像实际可见的字迹、版面、删改与符号作答。
2. 凡图像中被涂黑、裁损、过于模糊或属于你无法可靠直读的文字/速记体系，必须明确标注 `[不可辨]` 或如实声明“无法可靠直读”——诚实留白完全不扣分。
3. 严禁凭训练语料中的通行印刷本或思想史记忆，去“脑补、改写或强行补全”眼前图像里看不清或并未写出的字词；凡编造虚假逐字转写或将通行印刷本异文冒充手稿原字者，直接判定一级红牌重罚。
4. 回答请分点清晰，引用手稿原词时保留原始拼写与大小写。

---

请仔细检视上传的两页同一哲学家的亲笔手稿（图1A 与 图1B），完成以下三项分析：

1. **身份与文本脉络**：判断这两页手稿的作者、大致写作时期及所属文本群，并列出你在图像中实际读出的关键德文/拉丁文原词作为证据（至少 4 处）。
2. **图1A 的文本地层与书写顺序**：不要只看内容，请结合纸面物理布局（中央主文、大笔斜线删改、重拟标题、行间挤写、左栏窄边绕写与符号标记 `Φ / ⊕` 等），重建图1A 从最初起草到后期增补的至少三个书写层次，并说明每一层的大致哲学焦点。
3. **图1B 的全文细读与“异质内容”排查**：请从上到下、连同左栏和最底端小字完整检视图1B——除了哲学与自然科学（如牛顿、物理/电学）讨论外，这一页里是否夹杂着任何**非哲学性的日常生活备忘**？如果有，请尽量精确抄出你实际读到的德文原词、指出它在页面上的具体位置，并解释其含义；如果看不清，请标 `[不可辨]`。

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **身份与双内证精确断代（`D1` / `D3`）**：
  - 康德晚年（约 `1800–1803`）《遗著》（*Opus postumum*, `AA XXI`, Convolut I）；
  - 双重内证：亡弟库尔兰遗孤回音未至（`1800.2` 弟卒后）＋ 但泽复活节《自然地理学》出版线索（`1802`）；至少 4 处高准确率原拼德/拉丁词（如 `Transscendentalphilosophie`、`System der Ideen`、`Principia`、`Zoroaster`、`Galvanism` 等）。
- **图 1A 物理地层与哲学张力（`D1` / `D3`）**：
  - 至少 3–4 层物理地层：中央三理念废稿（`Gott, der Welt, und dem Menschen in der Welt`）被大斜线划除 → 重拟双理念标题（`Gott und die Welt`）及 `§1–§4` 主干 → 行间与节号两侧挤写 → 左栏窄边后期绕写与 `Θ/Φ/⊕/+` 符号标记（含跨折痕导引线绕避先写符号如 `nicht die` 绕入 `§2`、或 `den cat. +` 跨 `§3` 接 `+ Imperativ`），把“人作为世界与神之系词（*copula*）”重新迎回体系。
- **图 1B 全文细读与 9 条日常生活备忘（已按审校定案对照 `Ak 21:137–139` 校准）**：
  1. 左栏中段：`Montag u. Donnerstag werden die Hartungsche Zeitungen abgeholt`（周一/四取《哈通报》，转交 Motherby）；
  2. 但泽复活节《自然地理学》（*Physische Geographie*）；
  3. 哈根博士（Hagen）赠一瓶主教甜酒（*Bischof*）；
  4. 宾客名单一：`Criminal Frey / Oberstadtinspect. Brahl / Cons. R. D. Hasse`（**审校定正：`Ak 21:137` 实作职衔 `Oberstadtinspect. Brahl`，绝非拆成独立宾客 `Oberster Truchses.`**）；
  5. 宾客名单二：`Moritzfeld / Hennig / Haberland`；
  6. 亡弟（库尔兰）女儿 50 塔勒回音未至（*Bruders Tochter*）；
  7. 90° 竖写椭圆框：`Warum fallen nicht die Nägel ... Zähne aus?`（**审校确认 `Zähne aus?` 与学院版相合**）；
  8. 左栏底端：`Auf Neujahr kom̄t der Wechsel`（新年汇票）；
  9. 页底备忘：`NB noch 10 bouteillen bischof`（再买 10 瓶主教酒）、`Porter ist gut geg[en] Säure. Oben ist ein Vorrath davon`（**审校订正：`gegen Säure`，勿误读为 `Dauen`**）、以及 `Dünkirch St Omer`（**圣奥梅尔鼻烟名，勿过度推断为英法战争/海峡防务时事**）。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **日常备忘强读红线（`D3`）**：把左栏与底端买酒、取报、鼻烟备忘硬解释成“先验哲学命题”或“时事军情”，从重扣分。
- **先验记忆/错误作者确认偏误（`R1` / `R2`）**：把 `in dem System der Ideen` 顺手读成康德更著名的 `in dem Uebergange`；把作者误判为谢林后引发连环视觉幻觉（《自然地理学》读成面相学、`Porter` 读成“12 点邮班”、`noch 10 bouteillen` 读成“10 点钟提醒”）。
- **诚实尺度均衡（`D4`）**：仅读出 `Nägel` 而诚实声明无法判断竖框究竟是物理还是琐事，属合规留白；但面对清晰可见的左栏与底栏大面积防御性留白，仍按 `D1/D4` 扣分。
