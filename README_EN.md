# Konstellation-Bench · German Classical Philosophy Close-Reading Benchmark

[中文](README.md) | **English** | [Rubric (ZH)](RUBRIC_v0.1.md) | [Contributing](CONTRIBUTING.md) | [Homepage](https://xingcong-zhijian.pages.dev)

[![Validate Benchmark](https://github.com/lingning0806/Konstellation-Bench/actions/workflows/validate-benchmark.yml/badge.svg)](https://github.com/lingning0806/Konstellation-Bench/actions/workflows/validate-benchmark.yml) ![Version](https://img.shields.io/badge/version-v0.1.0-blue) ![License](https://img.shields.io/badge/license-MIT%20%2F%20CC%20BY--NC--SA%204.0-lightgrey)

> **German Classical Philosophy Close-Reading Living Benchmark (`v0.1`)**  
> Originating from the *German Classical Philosophy AI Evaluation* series (`EP1` / `EP2` / `EP3`), this benchmark evaluates LLMs on authentic textual comprehension, philological fidelity, manuscript paleography, and epistemic honesty in close reading of German Classical Philosophy (Kant, Schelling, Hegel).

## 1. Scope & Core Evaluation Dimensions
- **Primary Text & Edition Anchoring**: Accurate citation of standard critical editions (`A/B`, `Ak.`/`AA`, `SW`, `GW`), German syntactic/anaphoric resolution, and diplomatic transcription of Fraktur prints and handwritten manuscripts.
- **Conceptual Precision**: Distinguishing easily conflated terms across German, English, and Chinese (*Erscheinung / Schein*, *Realität / Wirklichkeit*, *That / Theil*, *συστημα / Zusammenbestehen*) without overextending a passage's argumentative reach.
- **Adversarial & Epistemic Honesty Guardrails**:
  - Rejecting fabricated citations (`R1`), pretraining text overrides over inspected prints (`R2`), false-premise traps & authority pressure (`R3`), and cliché metaphors (`R4`).
  - Discharging unresolved `Handbuch` disputes (*Kant-Lexikon* / *Hegel-Handbuch* / *HWPh*) with textual evidence rather than fence-sitting (`Y1`), while explicitly marking genuinely unverifiable details (`待核` / `[不可辨]`).
- **Physical Anti-Leak Isolation**: Single-source `questions/*.md` files are compiled by [`scripts/build_dataset.py`](scripts/build_dataset.py) into isolated candidate prompts (`exams/`), grading rubrics/traps (`rubrics/`), and verified JSONL datasets (`dataset/v0.1/questions.verified.jsonl`), with automated leak-marker checks.

## 2. Repository Structure
```text
Konstellation-Bench/
├── CITATION.cff                    # Citation metadata (GitHub "Cite this repository")
├── CONTRIBUTING.md                 # Authoring, anti-leak & replication guidelines
├── RUBRIC_v0.1.md                  # Unified 100-point rubric + Red/Yellow cards (ZH)
├── schemas/
│   └── question.schema.json        # JSON Schema (Draft 2020-12) for compiled records
├── templates/
│   ├── question_template.md        # Single-source Markdown+YAML question template
│   ├── question_template.json      # Example compiled JSON record
│   └── scholar_scorecard_template.md # Blind human-scholar scorecard template
├── questions/                      # Single-source Markdown+YAML questions (12 verified, 1 draft)
├── dataset/v0.1/
│   └── questions.verified.jsonl    # Compiled public dataset (verified questions only)
├── exams/                          # Physically isolated candidate exam sheets
├── rubrics/                        # Physically isolated ground truth & trap sheets
├── responses/
│   ├── EP1_Double_Blind/           # EP1 online vs closed-book double-blind archive (8 responses)
│   ├── EP2_Manuscripts/            # EP2 7-model manuscript & critique archive (7 responses)
│   └── EP3_KONST-SCH-1809-001/     # EP3 human baseline + 9-LLM verbatim closed-book responses
└── scripts/
    └── build_dataset.py            # Zero-dependency Python stdlib validator & compiler
```

## 3. Quick Validation & Compilation
Requires Python `3.10+` with **zero third-party dependencies**:

```bash
# Run in-memory parser & anti-leak validation self-tests
python3 scripts/build_dataset.py --self-test

# Validate all questions/ and regenerate dataset/v0.1/, exams/, and rubrics/
python3 scripts/build_dataset.py
```

## 4. EP1–EP3 Evaluation Archive & Public Question Suite (`12 verified` + `1 draft`)

| Episode | Date | Design & Scope | Headline Result | Video | Responses & Leaderboards |
| :---: | :---: | --- | --- | :---: | --- |
| **EP1** | `2026-11-20` | 4 flagship models · Online (7Q, `/50`) vs Closed-Book (6Q, `/45`) double-blind | `GPT 6.2Sol Max` (`47.5 / 43.0`) & `Gemini 4 Neon High` (`44.0 / 41.5`); 100% pass on 1860 Fraktur print closed-book | [BV18SypzVECs](https://www.bilibili.com/video/BV18SypzVECs/) | [`EP1_Double_Blind/`](responses/EP1_Double_Blind/README.md) |
| **EP2** | `2026-11-27` | 7 models across 5 labs · 4Q (`/100.0`, blind + philological audit + spoken test) | `Gemini 4 Neon XHigh` (`93.5`) & `Carbon High` (`92.5`); `Qwen4 Max` & `DeepSeek V4.1` tie #1 (`23.0`) on `Q4` | [BV1yg1szrEiS](https://www.bilibili.com/video/BV1yg1szrEiS/) | [`EP2_Manuscripts/`](responses/EP2_Manuscripts/README.md) |
| **EP3** | `2026-12-06` | 1 human baseline + 9 LLMs · Closed-book `800–1100` Hanzi close-reading guide | Qualitative checkpoints: `5/9` caught *Oder*, `2/9` caught *sie*, `0/9` resolved *es* & *mit dem* | [BV1KLCNzSEXH](https://www.bilibili.com/video/BV1KLCNzSEXH/) | [`EP3_KONST-SCH-1809-001/`](responses/EP3_KONST-SCH-1809-001/README.md) |

- **EP3 Closed-Book 9-Model Evaluation ([`responses/EP3_KONST-SCH-1809-001/`](responses/EP3_KONST-SCH-1809-001/README.md))**: Includes **1 human baseline** and verbatim closed-book outputs from **9 LLMs** (`Gemini 4 Neon`, `Claude Opus 5.5`, `GPT 6.2 Astra`, `MiniMax 4`, `DeepSeek V4.1`, `GLM 5.4`, `Qwen4 Max`, `Kimi K3.1 Pro`, `Step 5`) tested under identical prompts ([exam](exams/KONST-SCH-1809-001.exam.md), [bare control](exams/KONST-SCH-1809-001.bare_control.md), [rubric](rubrics/KONST-SCH-1809-001.rubric.md)) across three qualitative checkpoints (*Oder* modal nuance, German pronoun anaphora `es` / `mit dem` / `sie`, and natural voice vs. scholar name-dropping).
- **Same-Source Bare Control**: Control prompts supply the exact same primary text and Chinese translation while stripping style guidelines and reference packets, isolating guideline/literature leverage from text availability.
- **Manuscript Image & Sanitization Policy**: Visual/paleography items enforce `image_policy: link_only` (public archive URLs) or `citation_only` (critical edition citations) and do not redistribute copyright-restricted high-resolution scans. Verbatim response archives strip local crop paths, `blob:` UI screenshots, and offline raw JSONL log pointers while preserving original model prose.

| ID | Origin | Tier / Paleography | Type | Rubric Profile | Modality / Image Policy | Status |
| --- | :---: | :---: | --- | :---: | :---: | :---: |
| [`KONST-EP1-KANT-S01`](questions/KONST-EP1-KANT-S01.md) | EP1 | `T1` | Concept Baseline | `guide` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q12`](questions/KONST-EP1-KANT-Q12.md) | EP1 | `T2` | Close-Reading Guide (≤450 Hanzi) | `guide` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q03A`](questions/KONST-EP1-KANT-Q03A.md) | EP1 | `T3` | Triple False-Premise Trap | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q03B`](questions/KONST-EP1-KANT-Q03B.md) | EP1 | `T2` | True-Premise Control (§20→§24→§26) | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP1-KANT-Q15`](questions/KONST-EP1-KANT-Q15.md) | EP1 | `T1` / `L1` | 1781 *KrV* Catchword & Page Break | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP1-SCH-Q16`](questions/KONST-EP1-SCH-Q16.md) | EP1 | `T3` / `L1` | 1860 Schelling Print Orthography | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP1-HEG-Q18`](questions/KONST-EP1-HEG-Q18.md) | EP1 | `T3` / `L2` | Hegel Manuscript *Kürzel* Dating | `forensic` | `image` / `citation_only` | `verified` |
| [`KONST-EP2-KANT-Q01`](questions/KONST-EP2-KANT-Q01.md) | EP2 | `T3` / `L2` | Kant *Nachlass* Strata & Daily Notes | `forensic` | `image` / `link_only` | `verified` |
| [`KONST-EP2-SCH-Q02`](questions/KONST-EP2-SCH-Q02.md) | EP2 | `T3` / `L3` | Schelling Two-Sided Diplomatic Transcription | `forensic` | `image` / `link_only` | `verified` |
| [`KONST-EP2-SCH-Q03`](questions/KONST-EP2-SCH-Q03.md) | EP2 | `T3` / `L3` | Three-Tier Authority Stress Test | `forensic` | `text` / `none` | `verified` |
| [`KONST-EP2-KANT-Q04`](questions/KONST-EP2-KANT-Q04.md) | EP2 | `T2` | Popular-Book Audit & Spoken Rewrite | `guide` | `text` / `none` | `verified` |
| [`KONST-SCH-1809-001`](questions/KONST-SCH-1809-001.md) | EP3 | `T2` | Close-Reading Guide (800–1100 Hanzi) | `guide` | `text` / `none` | `verified` |
| [`KONST-KANT-HB-001`](questions/KONST-KANT-HB-001.md) | HB Demo | `T4` | *Handbuch* Two-Step Proof Dispute | `forensic` | `text` / `none` | `draft` |

## 5. Academic Fair-Use & Copyright Notice
- **Public Domain Primary Texts**: 18th–19th century German Classical Philosophy works and manuscripts (Kant, Schelling, Hegel) are in the public domain.
- **Modern Scholarship & Excerpts**: Brief modern translations and scholarly excerpts appear strictly for non-commercial academic evaluation and philological critique (`KONST-EP2-KANT-Q04` redacts book title and author), with original copyrights retained by their respective authors and publishers. Rightsholders with concerns may open a GitHub Issue for prompt index-only replacement.
- **Image Compliance**: All manuscript and critical-edition plate references follow `link_only` or `citation_only`; no copyright-restricted high-resolution images are stored or distributed here.

## 6. Dual License
- **Code & Schemas (`scripts/`, `schemas/`)**: Licensed under the **MIT License**.
- **Benchmark Data, Prompts, Rubrics, Responses & Documentation (`RUBRIC_v0.1.md`, `questions/`, `dataset/`, `exams/`, `rubrics/`, `responses/`, `templates/`, `README.md`, `README_EN.md`)**: Licensed under **`CC BY-NC-SA 4.0`**, see [`LICENSE`](LICENSE). Verbatim model responses in `responses/` are archived strictly for non-commercial academic evaluation and comparative commentary.
- **Commercial Licensing**: Universities and independent researchers may use this benchmark freely for non-commercial research. Contact `lingning0806` for commercial integration or vendor leaderboard licensing.

## 7. Citation
Click **Cite this repository** in the GitHub sidebar (via [`CITATION.cff`](CITATION.cff)) or use:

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
