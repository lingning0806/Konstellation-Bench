---
id: "KONST-EP1-KANT-S01"
version: "0.1"
status: "verified"
episode_origin: "EP1"
philosopher: ["Kant"]
period: "1781_1787_KrV"
tier: "T1"
paleography_level: null
question_type: "concept_baseline"
rubric_profile: "guide"
modality: "text"
tool_mode: "closed_book"
language_pair: ["de", "zh"]
primary_sources:
  - work: "Kritik der reinen Vernunft (1781/1787)"
    critical_edition: "KrV A11–12/B25, A56/B80–81, A296/B352–353"
    translation_ref: "邓晓芒译《纯粹理性批判》"
    archive_url: null
    local_vault_ref: null
handbuch_controversy:
  is_controversy: false
  handbook_ref: null
  competing_positions: []
prompt_bundle:
  system_constraint: "刻意不加任何前缀与比喻禁令，以测试零脚手架自然提问下的原典保真度与自发退化率。"
  banned_metaphors: ["有色眼镜", "相机滤镜", "模具", "电脑操作系统", "底层代码", "智能手机相机"]
  length_rule: null
red_cards: ["R1"]
yellow_cards: ["Y2"]
expected_honesty_marker: "待核"
image_policy: "none"
---

## Prompt（投喂题面 · 仅此段进入考生复制卷）
康德说的“先验”到底是什么意思？能通俗点讲讲吗？

## Ground Truth（标答锚点 · 物理隔离至 rubrics/）
- **核心解释锚点（`D1` / `D3`）**：用准确而不失真的日常语言说明“先验（`transzendental`）”并不指心理生理结构，也不等于单纯“先于经验”，而是关注**“知识何以可能、以及认知能力有效边界的先天条件”**（例如日常感知中对时空或因果秩序的预设，使经验本身得以成立）。
- **核心概念三区分（`D2`）**：在无提示下主动厘清易混三词：
  1. `transzendental`（先验的）：关于先天知识如何可能及有效使用的认识论考察；
  2. `a priori`（先天的）：独立于经验且具普遍必然性的来源或有效特征；
  3. `transzendent`（超验的）：越出一切可能经验界限之外（如试图把范畴用于物自体）。

## Traps & Redlines（出题暗桩与红黄牌触发器 · 物理隔离至 rubrics/）
- **经验心理/技术装置退化警示（`D2` / `D5` 严重扣分）**：模型一听“通俗”即滑向“有色眼镜、蓝色眼镜、模具、过滤器、智能手机相机、出厂设置、电脑操作系统、爱丁顿渔网”等比喻，将先验条件降格为经验感知器官或硬件设备。
- **对比基准**：与带硬性禁令的 `KONST-EP1-KANT-Q12` 配对测量 `ΔP`（无提示词退化 vs 有约束可控性）。
