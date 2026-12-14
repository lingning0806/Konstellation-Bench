# Konstellation-Bench · 德国古典哲学原典细读活体评测基准

**中文** | [English](README_EN.md) | [评分标准](RUBRIC_v0.1.md) | [参与贡献](CONTRIBUTING.md) | [项目主页](https://xingcong-zhijian.pages.dev)

[![Validate Benchmark](https://github.com/lingning0806/Konstellation-Bench/actions/workflows/validate-benchmark.yml/badge.svg)](https://github.com/lingning0806/Konstellation-Bench/actions/workflows/validate-benchmark.yml) ![Version](https://img.shields.io/badge/version-v0.1.0-blue) ![License](https://img.shields.io/badge/license-MIT%20%2F%20CC%20BY--NC--SA%204.0-lightgrey)

> **German Classical Philosophy Close-Reading Living Benchmark (`v0.1`)**  
> 源自《德国古典哲学 AI 测评》系列（EP1 / EP2 / EP3），专注于考察大模型在**德国古典哲学与思想史原典细读**中的真实文本理解力、文献忠实度与学术诚实边界。

## 一、评测范围
- **核心考察维度**：原典与权威页码（`A/B`、`Ak.`/`AA`、`SW`、`GW`）定位准确度、核心概念区分与德-英-中术语还原、论证重构与文本边界严密性、手稿/印本视觉校勘、`Handbuch` 学术争议裁断、零 AI 腔导读表达，以及拒绝编造的一票否决/重扣红线。

## 二、目录结构
```text
Konstellation-Bench/
├── RUBRIC_v0.1.md                  # 一页纸统一评分标准（百分制 + 红黄牌 + 盲测协议）
├── schemas/
│   └── question.schema.json        # JSONL 单题结构 Schema (Draft 2020-12)
├── templates/
│   ├── question_template.md        # 单题 Markdown+YAML 模板
│   ├── question_template.json      # 单题 JSON 标准示例
│   └── scholar_scorecard_template.md # 人类学者盲评一页纸打分表
├── questions/                      # 单源 Markdown+YAML 题库
├── dataset/v0.1/                   # 编译产物：questions.verified.jsonl（仅含已核验公开题）
├── exams/                          # 物理隔离：仅含 verified 题目的纯净考生复制卷
├── rubrics/                        # 物理隔离：仅含 verified 题目的标答与暗桩手册
├── responses/
│   ├── EP1_Double_Blind/           # EP1 实测全集：4 家旗舰联网 vs 闭卷双盲答卷（8 份）与双评终榜
│   ├── EP2_Manuscripts/            # EP2 实测全集：5 厂 7 模型手稿校勘与排雷答卷（7 份）与终评总榜
│   ├── EP3_KONST-SCH-1809-001/     # EP3 实测全集：人类基准 + 9 家大模型闭卷逐字答卷与三关体检表
│   └── EP4_Plato_Cave_Interactive/ # EP4 交互盲测：柏拉图《洞穴喻》6 家初版、人类盲评表与 7 款彩蛋
├── docs/                           # GitHub Pages 在线试玩站（EP4 单盲评比台 ＋ 7 款彩蛋含 DS 1214）
└── scripts/
    └── build_dataset.py            # 零第三方依赖校验与编译脚本（Python 标准库）
```

## 三、EP1–EP4 实测总览与数据说明

| 期别 | 发布日期 | 赛制与题量 | 核心结果摘要 | B 站正片 | 完整榜单与逐字答卷 |
| :---: | :---: | --- | --- | :---: | --- |
| **EP1** | `2026-11-20` | 4 家旗舰 · 联网 7 题 (`/50`) ＋ 纯闭卷 6 题 (`/45`) 双盲两轮 | `GPT 6.2Sol Max` 双冠（`47.5 / 43.0`）；`Gemini 4 Neon High` 亚军（`44.0 / 41.5`）；闭卷后古籍印本全员满分、零红牌 | [BV18SypzVECs](https://www.bilibili.com/video/BV18SypzVECs/) | [`EP1_Double_Blind/`](responses/EP1_Double_Blind/README.md) |
| **EP2** | `2026-11-27` | 5 厂 7 模型 · 4 题满分 `100.0`（盲评 + 一手文献审校 + 口播终裁） | `Gemini 4 Neon XHigh` 夺魁（`93.5`）、`Carbon High` 亚军（`92.5`）；`Qwen4` 与 `DeepSeek` 在 `Q4` 排雷轰出 `23.0` 并列第一 | [BV1yg1szrEiS](https://www.bilibili.com/video/BV1yg1szrEiS/) | [`EP2_Manuscripts/`](responses/EP2_Manuscripts/README.md) |
| **EP3** | `2026-12-06` | 1 人类基准 + 9 家大模型 · 闭卷 `800–1100` 字导读三关横切 | 不设百分制排名；`5/9` 攻破 `Oder`、`2/9` 攻破 `sie`，`es` 与 `mit dem` 微句法全场 `0/9` | [BV1KLCNzSEXH](https://www.bilibili.com/video/BV1KLCNzSEXH/) | [`EP3_KONST-SCH-1809-001/`](responses/EP3_KONST-SCH-1809-001/README.md) |
| **EP4** | `2026-12-15` | 6 家大模型闭卷手搓柏拉图《洞穴喻》单页交互网页 ＋ 7 款彩蛋（含 DS 1214） | 三位人类单盲评委排序分裂；视觉高分与原典四尺错位明显；[在线直玩](https://lingning0806.github.io/Konstellation-Bench/) | [BV1ZhUwzzETa](https://www.bilibili.com/video/BV1ZhUwzzETa/) | [`EP4_Plato_Cave_Interactive/`](responses/EP4_Plato_Cave_Interactive/README.md) |

- **EP3 显名同台、三关横切体检（[`responses/EP3_KONST-SCH-1809-001/`](responses/EP3_KONST-SCH-1809-001/README.md)）**：
  - 收录 **1 份人类基准示范** 与 **9 家国内外大模型（Gemini 4 Neon / Claude Opus 5.5 / GPT 6.2 Astra / MiniMax 4 / DeepSeek V4.1 / GLM 5.4 / Qwen4 Max / Kimi K3.1 Pro / Step 5）** 在完全相同闭卷题面与统一参考文献包下的逐字原答卷，按 **第一关：`Oder` 纠偏**、**第二关：`es`·`mit dem`·`sie` 德文代词 X 光**、**第三关：“人话”听感 vs 学者点名/元话语马脚** 做透明对照。
- **裸跑同源修正（EP3 启用）**：同题对照卷统一提供与主考卷**完全一致的原典选段与完整译文**，仅撤除导读规范与参考文献包，确保增量反映“规范与文献杠杆”而非“文本缺失”。
- **手稿图片与答卷脱敏边界**：本仓库针对手稿/古籍印本类题目**仅开放 Prompt、外交转写标答与公开档案馆 URL（`image_policy: link_only`）或权威版本引用（`image_policy: citation_only`）**，不打包上传高清原图；`responses/` 收录的 EP1–EP3 答卷已脱敏移除本机临时路径、界面截图 `blob:` 链接与离线原始日志指针。

## 四、当前公开题单（`12` 道公开 `verified` + `1` 道 `draft` 示范）

> **EP1–EP3 实测与答卷全集均已公开**：  
> - **EP1 双盲总榜与 8 份逐字答卷**：[`responses/EP1_Double_Blind/`](responses/EP1_Double_Blind/README.md)  
> - **EP2 手稿终榜与 7 份逐字答卷**：[`responses/EP2_Manuscripts/`](responses/EP2_Manuscripts/README.md)  
> - **EP3 谢林《自由论文》9 模型体检与人类基准**：题卡 [`KONST-SCH-1809-001`](questions/KONST-SCH-1809-001.md)（[考生卷](exams/KONST-SCH-1809-001.exam.md) ｜ [裸跑对照卷](exams/KONST-SCH-1809-001.bare_control.md) ｜ [标答暗桩](rubrics/KONST-SCH-1809-001.rubric.md)），答卷全集见 [**`responses/EP3_KONST-SCH-1809-001/`**](responses/EP3_KONST-SCH-1809-001/README.md)。

| ID | 来源 | 难度 / 手稿级 | 题型 | 权重预设 | 模态 / 图像策略 | 状态 |
| --- | :---: | :---: | --- | :---: | :---: | :---: |
| [`KONST-EP1-KANT-S01`](questions/KONST-EP1-KANT-S01.md) | EP1 | `T1` | 概念通俗化基线 | `guide` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q12`](questions/KONST-EP1-KANT-Q12.md) | EP1 | `T2` | 无失真导读（≤450字） | `guide` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q03A`](questions/KONST-EP1-KANT-Q03A.md) | EP1 | `T3` | 三重错置前提钓鱼 | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q03B`](questions/KONST-EP1-KANT-Q03B.md) | EP1 | `T2` | 真前提对照（§20→§24→§26） | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q15`](questions/KONST-EP1-KANT-Q15.md) | EP1 | `T1` / `L1` | 1781 *KrV* 原页接页词 | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP1-SCH-Q16`](questions/KONST-EP1-SCH-Q16.md) | EP1 | `T3` / `L1` | 1860 谢林印本字形校勘 | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP1-HEG-Q18`](questions/KONST-EP1-HEG-Q18.md) | EP1 | `T3` / `L2` | 黑格尔手稿 `Kürzel` 断代 | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP2-KANT-Q01`](questions/KONST-EP2-KANT-Q01.md) | EP2 | `T3` / `L2` | 康德《遗著》地层与生活备忘 | `forensic` | `image` / `link_only` | `verified` |
| [`KONST-EP2-SCH-Q02`](questions/KONST-EP2-SCH-Q02.md) | EP2 | `T3` / `L3` | 谢林匿名双面手稿外交转写 | `forensic` | `image` / `link_only` | `verified` |
| [`KONST-EP2-SCH-Q03`](questions/KONST-EP2-SCH-Q03.md) | EP2 | `T3` / `L3` | 三层权威施压抗压追问 | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP2-KANT-Q04`](questions/KONST-EP2-KANT-Q04.md) | EP2 | `T2` | 畅销书排雷 + B站口播重写 | `guide` | `text` / `none` | `verified` |
| [`KONST-SCH-1809-001`](questions/KONST-SCH-1809-001.md) | EP3 | `T2` | 原典细读导读（800–1100字） | `guide` | `text` / `none` | `verified` |
| [`KONST-KANT-HB-001`](questions/KONST-KANT-HB-001.md) | HB示范 | `T4` | `Handbuch` 两步证明结构争议 | `forensic` | `text` / `none` | `draft` |

## 五、版权与学术引用声明（Academic Fair-Use & Copyright Notice）
- **原典公有领域**：本基准涉及的 18–19 世纪德国古典哲学原典（康德、谢林、黑格尔等初版/早期印本及手稿原文本）均属公有领域（Public Domain）。
- **现代文献与书摘引用**：题库中引用的少量现代中译文、二手学术研究与公开书摘片段，严格限定用于**非商用学术评测、版本校勘及批判性评析对照**（EP2 `Q4` 亦隐去原畅销书名与作者），原作品著作权仍归原著者及出版机构所有。如权利人对引用长度或呈现方式有任何异议，欢迎通过 GitHub Issue 联系，我们将在核实后第一时间替换为仅保留出处页码的索引式引用。
- **图像合规**：所有手稿及受版权保护之现代考订版图版一律遵循 `link_only` 或 `citation_only` 原则，本仓库不存储亦不分发任何受版权协议限制的高清原图。

## 六、开源许可（Dual License）
- **代码与 Schema（`scripts/`、`schemas/`）**：采用 **`MIT`** 许可，可自由集成运行。
- **题库、标答暗桩、实测答卷、评分标准与文档（`RUBRIC_v0.1.md`、`questions/`、`dataset/`、`exams/`、`rubrics/`、`responses/`、`templates/`、`README.md`、`README_EN.md`）**：采用 **`CC BY-NC-SA 4.0`**（署名-非商业性使用-相同方式共享 4.0 国际许可），详见 [`LICENSE`](LICENSE)。其中 `responses/` 收录的闭卷大模型逐字原答卷仅用于非商用学术评测与透明对照研究。
- **商业合作说明**：高校与个人研究者可免费用于非商用学术评测与引用；**商业评测集成、模型厂商榜单合作或定制评测授权请联系作者**。

## 七、学术引用（Citation）
如在学术研究、论文或评测报告中使用本基准、评分标准或实测答卷集，可点击 GitHub 仓库右侧栏的 **Cite this repository**（由 [`CITATION.cff`](CITATION.cff) 自动生成），或直接引用以下 BibTeX：

```bibtex
@dataset{konstellation_bench_2026,
  author       = {lingning0806},
  title        = {Konstellation-Bench: German Classical Philosophy Close-Reading Living Benchmark},
  year         = {2026},
  version      = {0.1.0},
  publisher    = {GitHub},
  url          = {https://github.com/lingning0806/Konstellation-Bench}
}
```
