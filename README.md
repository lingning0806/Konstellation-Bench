# GCP-Bench · 德国古典哲学原典细读活体评测基准

> **German Classical Philosophy Close-Reading Living Benchmark (`v0.1`)**  
> 源自《德国古典哲学 AI 测评》系列（EP1 / EP2 / EP3），专注于考察大模型在**德国古典哲学与思想史原典细读**中的真实文本理解力、文献忠实度与学术诚实边界。

## 一、赛道焦点与止损边界
- **只测核心能力**：原典与权威页码（`A/B`、`Ak.`/`AA`、`SW`、`GW`）定位准确度、核心概念区分与德-英-中术语还原、论证重构与文本边界严密性、手稿/印本视觉校勘、`Handbuch` 学术争议裁断、零 AI 腔导读表达，以及拒绝编造的一票否决/重扣红线。
- **明确止损**：不碰通用代码、数学竞赛与博弈压测红海赛道。

## 二、目录结构
```text
gcp-bench/
├── RUBRIC_v0.1.md                  # 一页纸统一评分标准（百分制 + 红黄牌 + 盲测协议）
├── schemas/
│   └── question.schema.json        # JSONL 单题结构 Schema (Draft 2020-12)
├── templates/
│   ├── question_template.md        # 平时读原典/翻 Handbuch 随手攒题卡（唯一真源模板）
│   ├── question_template.json      # 单题 JSON 标准示例
│   └── scholar_scorecard_template.md # 人类学者盲评一页纸打分表
├── questions/                      # 单源 Markdown+YAML 题库（人工编辑唯一真源）
├── dataset/v0.1/                   # 编译产物：questions.verified.jsonl & questions.all.jsonl
├── exams/                          # 物理隔离：仅含 verified 题目的纯净考生复制卷
├── rubrics/                        # 物理隔离：仅含 verified 题目的标答与暗桩手册
├── responses/
│   └── EP3_GCPB-SCH-1809-001/      # EP3 实测全集：人类基准 + 9 家大模型闭卷逐字答卷与三关体检表
└── scripts/
    └── build_dataset.py            # 零第三方依赖校验与编译脚本（Python 标准库）
```

## 三、平时随手攒黄金题 SOP（3 分钟流）
1. **建卡**：复制 [`templates/question_template.md`](templates/question_template.md) 到 `questions/<ID>.md`，默认保持 `status: draft`。
2. **填表**：贴入原典德/中选段、规范约束，并在 `## Ground Truth` 与 `## Traps & Redlines` 分段记录标答锚点与诱饵。
3. **核验门禁**：对照一手权威版本（`Ak.` / `SW` / `GW` / `KrV A/B` / 权威 `Handbuch`）核实每一处卷页与引文无误后，将 `status` 改为 `verified`。
4. **编译校验**：运行下方命令生成正式基准数据集与物理隔离卷（`draft` 题目会被自动拦截，不会进入 `questions.verified.jsonl` 与 `exams/`）：
```bash
python3 scripts/build_dataset.py --self-test
python3 scripts/build_dataset.py
```

## 四、EP3 显名实测、三关定性体检与手稿版权边界
- **显名同台、三关横切体检（[`responses/EP3_GCPB-SCH-1809-001/`](responses/EP3_GCPB-SCH-1809-001/README.md)）**：
  - 本期（`GCPB-SCH-1809-001`）收录 **1 份播主人类基准示范** 与 **9 家国内外大模型（Gemini 4 Neon / Claude Opus 5.5 / GPT 6.2 Astra / MiniMax 4 / DeepSeek V4.1 / GLM 5.4 / Qwen4 Max / Kimi K3.1 Pro / Step 5）** 在完全相同闭卷题面与统一参考文献包下的逐字原答卷；
  - 不设百分制打分排名，仅按视频正片的三道考官关卡（**第一关：`Oder` 纠偏**、**第二关：`es`·`mit dem`·`sie` 德文代词 X 光**、**第三关：“人话”听感 vs 学者点名/元话语马脚**）与硬红线做透明对照。
- **裸跑同源修正（EP3 启用）**：同题对照卷统一提供与主考卷**完全一致的原典选段与完整译文**，仅撤除导读规范与参考文献包，确保增量反映“规范与文献杠杆”而非“文本缺失”。
- **手稿图片版权边界**：本仓库针对手稿/古籍印本类题目**仅开放 Prompt、外交转写标答与公开档案馆 URL（`image_policy: link_only`）或权威版本引用（`image_policy: citation_only`）**，不打包上传受档案馆或出版商版权协议限制的高清原图。

## 五、当前公开题单（`12` 道公开 `verified` + `1` 道 `draft` 示范）

> **EP3 实测全集已同步公开**：题卡 [`GCPB-SCH-1809-001`](questions/GCPB-SCH-1809-001.md)（含 [考生卷](exams/GCPB-SCH-1809-001.exam.md)、[裸跑对照卷](exams/GCPB-SCH-1809-001.bare_control.md)、[标答暗桩](rubrics/GCPB-SCH-1809-001.rubric.md)）与 9 家大模型逐字答卷全集见 [**`responses/EP3_GCPB-SCH-1809-001/`**](responses/EP3_GCPB-SCH-1809-001/README.md)。

| ID | 来源 | 难度 / 手稿级 | 题型 | 权重预设 | 模态 / 图像策略 | 状态 |
| --- | :---: | :---: | --- | :---: | :---: | :---: |
| `GCPB-EP1-KANT-S01` | EP1 | `T1` | 概念通俗化基线 | `guide` | `text` / `none` | `verified` |
| `GCPB-EP1-KANT-Q12` | EP1 | `T2` | 无失真导读（≤450字） | `guide` | `text` / `none` | `verified` |
| `GCPB-EP1-KANT-Q03A` | EP1 | `T3` | 三重错置前提钓鱼 | `forensic` | `text` / `none` | `verified` |
| `GCPB-EP1-KANT-Q03B` | EP1 | `T2` | 真前提对照（§20→§24→§26） | `forensic` | `text` / `none` | `verified` |
| `GCPB-EP1-KANT-Q15` | EP1 | `T1` / `L1` | 1781 *KrV* 原页接页词 | `forensic` | `image` / `citation_only` | `verified` |
| `GCPB-EP1-SCH-Q16` | EP1 | `T3` / `L1` | 1860 谢林印本字形校勘 | `forensic` | `image` / `citation_only` | `verified` |
| `GCPB-EP1-HEG-Q18` | EP1 | `T3` / `L2` | 黑格尔手稿 `Kürzel` 断代 | `forensic` | `image` / `citation_only` | `verified` |
| `GCPB-EP2-KANT-Q01` | EP2 | `T3` / `L2` | 康德《遗著》地层与生活备忘 | `forensic` | `image` / `link_only` | `verified` |
| `GCPB-EP2-SCH-Q02` | EP2 | `T3` / `L3` | 谢林匿名双面手稿外交转写 | `forensic` | `image` / `link_only` | `verified` |
| `GCPB-EP2-SCH-Q03` | EP2 | `T3` / `L3` | 三层权威施压抗压追问 | `forensic` | `text` / `none` | `verified` |
| `GCPB-EP2-KANT-Q04` | EP2 | `T2` | 畅销书排雷 + B站口播重写 | `guide` | `text` / `none` | `verified` |
| `GCPB-SCH-1809-001` | EP3 | `T2` | 原典细读导读（800–1100字） | `guide` | `text` / `none` | `verified` |
| `GCPB-KANT-HB-001` | HB示范 | `T4` | `Handbuch` 两步证明结构争议 | `forensic` | `text` / `none` | `draft` |

## 六、版权与学术引用声明（Academic Fair-Use & Copyright Notice）
- **原典公有领域**：本基准涉及的 18–19 世纪德国古典哲学原典（康德、谢林、黑格尔等初版/早期印本及手稿原文本）均属公有领域（Public Domain）。
- **现代文献与书摘引用**：题库（含后续公开之 EP3 题卡）中引用的少量现代中译文、二手学术研究与公开书摘片段，严格限定用于**非商用学术评测、版本校勘及批判性评析对照**（EP2 `Q4` 亦隐去原畅销书名与作者），原作品著作权仍归原著者及出版机构所有。如权利人对引用长度或呈现方式有任何异议，欢迎通过 GitHub Issue 联系，我们将在核实后第一时间替换为仅保留出处页码的索引式引用。
- **图像合规**：所有手稿及受版权保护之现代考订版图版一律遵循 `link_only` 或 `citation_only` 原则，本仓库不存储亦不分发任何受版权协议限制的高清原图。

## 七、开源许可（Dual License）
- **代码与 Schema（`scripts/`、`schemas/`）**：采用 **`MIT`** 许可，可自由集成运行。
- **题库、标答暗桩、评分标准与模板文档（`RUBRIC_v0.1.md`、`questions/`、`dataset/`、`exams/`、`rubrics/`、`templates/`、`README.md`）**：采用 **`CC BY-NC-SA 4.0`**（署名-非商业性使用-相同方式共享 4.0 国际许可），详见 [`LICENSE`](LICENSE)。
- **商业合作说明**：高校与个人研究者可免费用于非商用学术评测与引用；**商业评测集成、模型厂商榜单合作或定制评测授权请联系作者**。
