# 参与贡献与出题规范 / Contributing Guide

欢迎为 **Konstellation-Bench** 提交学术勘误、新题建议、闭卷模型复现答卷或校验工具改进。提交 Issue 或 Pull Request 前，请阅读以下核心规范：

---

## 一、单源出题与自动编译流程（Single-Source Authoring）

本仓库以 `questions/*.md` 为**唯一单源事实（Single Source of Truth）**，**不要手动直接编辑** `dataset/v0.1/`、`exams/` 或 `rubrics/` 下的编译产物。

1. 复制模板 [`templates/question_template.md`](templates/question_template.md)，在 `questions/` 下新建文件，命名遵循 `KONST-<思想家>-<年份或专题>-<三位序号>.md`（或既定专题编号）。
2. 在 YAML Frontmatter 中按 [`schemas/question.schema.json`](schemas/question.schema.json) 填写完整元数据：
   - 尚未核对权威卷页（`A/B`、`Ak.`/`AA`、`SW`、`GW`）前，`status` 保持为 `draft`；
   - 仅当 `critical_edition`、`Ground Truth` 与 `Traps & Redlines` 均已核实完整，才可将 `status` 设为 `verified`。
3. 正文严格按以下二级标题分区：
   - `## Prompt（...）`：纯考生题面（严禁包含任何标答锚点或暗桩关键词）；
   - `## Bare Control Prompt（...）`（可选）：同源裸跑对照卷；
   - `## Ground Truth（...）`：标答锚点（编译时自动物理隔离至 `rubrics/`）；
   - `## Traps & Redlines（...）`：出题暗桩与红黄牌触发器（物理隔离至 `rubrics/`）。
4. 提交前在仓库根目录运行零依赖校验与编译脚本：

```bash
python3 scripts/build_dataset.py --self-test
python3 scripts/build_dataset.py
```

请确保新生成或更新的 `dataset/v0.1/questions.verified.jsonl`、`exams/*.md` 与 `rubrics/*.md` 一并纳入提交（CI 会检查编译产物是否与 `questions/` 同步）。

---

## 二、物理隔离、隐私与版权红线（Anti-Leak & Copyright）

1. **严禁提交未公开与隐私目录**：`private_staging/`、`raw_images_private/`、`sealed_keys/` 与 `dataset/v0.1/questions.all.jsonl`（含未核验 `draft` 题）已被 `.gitignore` 屏蔽，切勿强制提交。
2. **严禁泄露本地路径**：所有跟踪文件与 `local_vault_ref` 字段均不得包含本机绝对路径或私人网盘/同步盘挂载目录（公开库中 `local_vault_ref` 请置为 `null`）。
3. **图像版权合规**：涉及古籍印本或手稿的题目（`modality: image`）只允许使用：
   - `image_policy: link_only`（填写公开档案馆 `archive_url`）；或
   - `image_policy: citation_only`（填写权威考订版 `critical_edition`）。  
   严禁将受版权保护的高清图版或扫描件上传至本仓库。
4. **闭卷复现提交规范**：向 `responses/` 提交模型复现答卷时，必须在零记忆独立会话、关闭联网与外部文献检索（`closed_book`）条件下完成，并逐字保留模型原输出（仅统计净汉字数，不做正文润色）。

---

## 三、反馈通道

- **原典页码勘误 / 标答或版权异议**：使用 Issue 模板 [**Errata & Copyright**](.github/ISSUE_TEMPLATE/errata-or-copyright.yml)。
- **新题提议 / 模型闭卷复现**：使用 Issue 模板 [**Proposal & Replication**](.github/ISSUE_TEMPLATE/question-or-eval-proposal.yml)。
- 详细评分尺度请参见 [`RUBRIC_v0.1.md`](RUBRIC_v0.1.md)。
