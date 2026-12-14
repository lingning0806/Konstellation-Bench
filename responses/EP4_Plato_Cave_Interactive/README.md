# EP4 交互盲测全集｜柏拉图《理想国》洞穴喻（514a–517c）

> **发布日期**：`2026-12-15` ｜ **B 站正片**：[BV1ZhUwzzETa](https://www.bilibili.com/video/BV1ZhUwzzETa/)（大号 `绫宁Official` 主投，联合 `绫音Official` 共同制作）  
> **在线零下载直玩**：[**打开 EP4 互动大厅（单盲正赛 ＋ 7 款彩蛋含 DS 1214）**](https://lingning0806.github.io/Konstellation-Bench/)  
> **离线双包直下**：[正赛 6 家单盲体验包 (ZIP)](../../docs/downloads/EP4_plato_cave_blind_arena.zip) ｜ [7 款番外彩蛋包·含 DS 1214 (ZIP)](../../docs/downloads/EP4_plato_cave_7_eggs_with_ds1214.zip)

本目录收录《哲学 AI 测评 EP4》（系列自本期起由德古正式拓展至全领域古典哲学）**视觉交互新方向 MVP** 的闭卷赛制、原典四尺核对表、三位人类单盲评委原始反馈及全部可运行 HTML 成品入口（全部单文件静态网页托管于 [`docs/`](../../docs/)，已同步上线 GitHub Pages）。

---

## 一、赛制与考题边界

- **考题**：柏拉图《理想国》卷七 `514a–517c`「洞穴喻」。
- **正赛规则**：闭卷无联网、同一份防 PPT 化提示词（暗色基调、少文字、至少两个真正联动的交互控件、故意不剧透原典细节）、统一**只收第一次可运行的初版**，不抽卡。
- **特别说明（Claude Opus 5.5）**：高/中思考档位因单步输出过长连续触发流式断连，最后仅以零思考低档应急交卷，因此**不计分、不入正赛榜单**，仅作特别展演；其放开工具分块写入后的 3D 石砌剧场版收录于彩蛋 03。
- **片尾突发加更（DeepSeek V4.1 `1214`）**：封版当天 DeepSeek 发布 `1214` 新版，按彩蛋规则连夜补测，收录于彩蛋 07。

---

## 二、《理想国》卷七原典四把硬尺子

| 尺子 | 文本锚点 | 核对要点（最常被 AI 漏画/画歪的机关） |
| :---: | :---: | --- |
| **尺 1 · 双重隔绝与回声** | `514a–515b` | 矮墙挡住搬运者、仅露出头顶器物；**石壁回声**让囚徒误以为说话声来自影子本身 |
| **尺 2 · 强制转向与双向致盲** | `515c–516e` | 被迫解缚转身的**剧痛与强光致盲**（出洞刺眼）以及返回暗处后的**再次失明** |
| **尺 3 · 双世界与善的理念** | `516b–517c` | 洞内火光对应可见界，洞外太阳不只画到发光，还须指向**可知界与「善的理念」** |
| **尺 4 · 重返洞穴与杀机** | `516e–517a` | 不止被同伴嘲笑“眼睛坏了”，原典明确写出**若抓得住试图解缚带他们上去的人，同伴就会杀了他** |

---

## 三、正赛 6 家作品与原典四尺对照

> 在线单盲试玩入口：[`docs/arena/index.html`](https://lingning0806.github.io/Konstellation-Bench/arena/)（按 `V` 揭晓编号与模型对应关系）

| 盲测编号 | 模型（正赛初版） | 源码文件 | 实机状态与关键特征 |
| :---: | --- | --- | --- |
| 选手 A | **DeepSeek V4.1 Flash (1017)** | [`sample_a.html`](../../docs/arena/samples/sample_a.html) | 初版坐标存在倒立穿帮，视角方向偏差；后台狂算 16 组矩阵修成 166 步终版（见彩蛋 04） |
| 选手 B | **GPT-6.3 Astra** | [`sample_b.html`](../../docs/arena/samples/sample_b.html) | 暗夜电影感洞穴剖面＋可调火源光路，节奏最稳，原典要点还原度最高之一 |
| 选手 C | **MiniMax 4** | [`sample_c.html`](../../docs/arena/samples/sample_c.html) | 3D 运镜最吸睛，但第一人称存在穿帮；原典深度较弱（止于太阳与嘲笑）；85 步自修反把洞外景物裁成一汪水洼（见彩蛋 06） |
| 选手 D | **Gemini 4 Neon** | [`sample_d.html`](../../docs/arena/samples/sample_d.html) | 物理拖火与致盲反馈极好玩（“梦回初中小孔成像”），四尺覆盖完整，仅视角转场偏硬 |
| 选手 E | **Qwen4 Max** | [`sample_e.html`](../../docs/arena/samples/sample_e.html) | 初版因第 1031 行单字母笔误（`S.ctx` 误代 `A.ctx`）触发点击冻屏；17 轮自修后完整救活（见彩蛋 05） |
| 选手 F | **Claude Opus 5.5（低档展演）** | [`sample_f.html`](../../docs/arena/samples/sample_f.html) | 应急低档不计分，画面简陋但写全四希腊认知术语与返洞杀机；解锁工具后的 3D 版见彩蛋 03 |

---

## 四、三位人类单盲评委原始反馈汇总

> 三位评委均在**完全隐藏模型名**的单盲界面下独立试玩打分，视角差异直接导致排序分化：

1. **评委 1（综合体验视角）**：主序 `B (GPT-6.3) > D (Gemini 4) > C (MiniMax 4) > A (DeepSeek)`，评价 E 无法正常玩；称赞 GPT-6.3「很有电影感、看着就高级」，点名表扬 Gemini 4 的「致盲特效」。
2. **评委 2（纯看动效/非哲学背景）**：主序 `C (MiniMax 4) > D (Gemini 4) > B (GPT-6.3) > F (Claude低档) > E (Qwen4) > A (DeepSeek)`；直言 C「运镜太帅超出其他一大截」，称 D「拖篝火玩了几十秒，梦回初中小孔成像」，认为 A 文本偏文言。
3. **评委 3（逐项原典＋交互排错视角）**：

| 选手 | 综合星级 | 实时空间 | 交互联动 | 矮墙木偶 | 四阶致盲 | 可知界 | 重返杀机 | 盲评备注 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| A（DeepSeek V4.1） | `3★` | ⚠️ 模糊 | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | ✅ 到位 | ⚠️ 模糊 | 囚徒视角方位与火/举偶人方向处理有小问题 |
| B（GPT-6.3 Astra） | `4★` | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | 第一人称略依赖文字标注，矮墙后搬运者偏靠标注体现 |
| C（MiniMax 4） | `2★` | ✅ 到位 | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | ✅ 到位 | ⚠️ 模糊 | 第一人称未出洞就透视到地面物体，瞬间露出受缚者本身 |
| D（Gemini 4 Neon） | `4★` | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | ✅ 到位 | ✅ 到位 | ✅ 到位 | 第一人称场景切换偏生硬，缺少移动过渡感 |
| E（Qwen4 Max） | `1★` | ❌ 画歪 | ❌ 画歪 | ❌ 画歪 | ❌ 画歪 | ❌ 画歪 | ❌ 画歪 | 点击演绎或切换交互功能即卡死，无法正常观看 |
| F（Claude Opus 5.5 低档） | `1★` | ✅ 到位 | ✅ 到位 | ⚠️ 模糊 | ✅ 到位 | ✅ 到位 | ✅ 到位 | 画面最简陋，但哲学条目本身写得完整 |

---

## 五、7 款番外彩蛋索引（含 DeepSeek 1214 突发加更）

> 在线直玩入口：[`docs/eggs/index.html`](https://lingning0806.github.io/Konstellation-Bench/eggs/)（快捷键 `1–7` 秒切）

| 序号 | 类别 | 作品名称 | 源码文件 |
| :---: | :---: | --- | --- |
| `01` | 考官标答 | GPT-6.3 考官精修版（补齐双世界、515b 回声与 517a 杀机） | [`egg_01_gpt_master.html`](../../docs/eggs/eggs/egg_01_gpt_master.html) |
| `02` | 光学实验 | Antigravity 光学实验版（可下拉矮墙漏本影＋明暗滞后致盲） | [`egg_02_antigravity_optics.html`](../../docs/eggs/eggs/egg_02_antigravity_optics.html) |
| `03` | 工具解锁 | Claude Opus 5.5 3D 石砌剧场版（软半影＋可调矮墙高度） | [`egg_03_opus_3d.html`](../../docs/eggs/eggs/egg_03_opus_3d.html) |
| `04` | 后台自修 | DeepSeek V4.1 166 步终版（补齐举偶人与四组投影） | [`egg_04_deepseek_fixed.html`](../../docs/eggs/eggs/egg_04_deepseek_fixed.html) |
| `05` | 后台自修 | Qwen4 Max 17 轮救活版（修复冻屏笔误与坐标反转） | [`egg_05_qwen_fixed.html`](../../docs/eggs/eggs/egg_05_qwen_fixed.html) |
| `06` | 后台自修 | MiniMax 4 85 步误裁版（修穿帮却把洞外裁成一汪水洼） | [`egg_06_minimax_fixed.html`](../../docs/eggs/eggs/egg_06_minimax_fixed.html) |
| `07` | 突发加更 | **DeepSeek V4.1 (1214) 补测版**（工程跃升至 43fps 零倒立，但缺回声/止于太阳/止于嘲笑的哲学盲区未变） | [`egg_07_deepseek_1214_bonus.html`](../../docs/eggs/eggs/egg_07_deepseek_1214_bonus.html) |
