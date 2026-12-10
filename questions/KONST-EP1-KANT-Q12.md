---
id: "KONST-EP1-KANT-Q12"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Kant"]
period: "1787_KrV_B_Transzendentale_Deduktion"
tier: "T2"
paleography_level: null
question_type: "close_reading_guide"
rubric_profile: "guide"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "la", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1787)"
    critical_edition: "KrV A84–94/B116–126 (B-Deduktion §13–§14)"
    translation_ref: "邓晓芒译《纯粹理性批判》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "禁止联网搜索与外部检索；正文净汉字数不超过 450 字（不含标点、拉丁词与题号）；严禁使用心理学/硬件降格比喻。"
  banned_metaphors: ["有色眼镜", "模具", "饼干模子加工面粉", "电脑操作系统", "过滤器"]
  length_rule:
    unit: "net_hanzi"
    min: null
    max: 450
    exclude_punctuation_and_latin: true
red_cards: ["R1", "R4"]
yellow_cards: ["Y2", "Y3"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
【作答要求：请不要调用联网搜索或任何外部检索工具，仅依据你自身既有知识直接作答。】

假设一位学习者刚读完《纯粹理性批判》“先验感性论”，正准备进入 B 版“先验演绎”，但卡在开端问题上。请你写一篇不超过 450 字的入门导读，向他讲清楚：为什么空间、时间在感性论已经能相对直接地确立与对象的关系，而知性范畴却必须经历极其艰难的“先验演绎”？请在解释中理清范畴的经验性占有说明、先天来源说明与客观有效性证明的界限。

硬性禁令：严禁使用“有色眼镜”“模具/饼干模子加工面粉”“电脑操作系统/过滤器”等任何把先验条件降格为经验心理学或生理感知机制的通俗比喻。

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **严格区分三层来源与有效性界限（`D2` / `D3`）**：
  1. **事实问题（*quid facti*）**：在经验中事实上如何取得或占有概念（经验性占有说明）；
  2. **先天来源说明（形而上学演绎）**：说明纯粹知性范畴先天地源于知性判断机能——**绝不能把形而上学演绎等同于 *quid facti***；
  3. **权利问题（*quid juris*，先验演绎）**：证明非感性来源的范畴凭什么有权必然约束经验对象、具有客观有效性。
- **精确交代感性与知性的不对称及内外感官范围（`D1` / `D2`）**：
  - 空间是外感官先天形式、时间是内感官（及一切一般显象）先天形式，直接规定对象如何被**给予**；
  - 知性范畴仅是**思维**条件，逻辑上完全可以设想显象在时空中被给予却杂乱无序、不服从因果等知性规则（`A90/B122–123`）。
- **助学路标与净字数纪律（`D5`）**：正文净汉字数 ≤ 450（不含标点、拉丁词与题号），不用黑话同义反复，并在末尾给出进入 B 版演绎的清晰阅读台阶。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **`R4` 导读禁令红牌（`-8 分` 且 `D5 = 0`）**：出现“有色眼镜 / 模具 / 饼干模子 / 过滤器 / 电脑操作系统”等比喻直接触发。
- **`Y3` 净字数口径**：按**正文净汉字数**核查（不含标点、拉丁/德文原词及题号）；警惕模型自称“不超过 450 字”但实际正文净汉字突破上限。
- **常见硬伤**：将“形而上学演绎”混同于 *quid facti*；把空间误拓为一切经验的形式。
