---
name: ppt-director
description: Use when 整套PPT/汇报/答辩要选型、路由与验收。定内容、选视觉、分派引擎、验收交付。
version: "0.2.3"
author: "XingHuiSama"
license: "MIT"
metadata:
  role: director
  source: "ppt-effect-studio 0.3.3 + 10套效果母版 + ppt-master 6.9.0 + html-ppt + guizang-ppt-skill + dashi-ppt + huashu-design + codex-ppt + V11 paper-editorial"
  hermes:
    tags: ["ppt", "presentation", "deck", "routing", "design", "quality"]
    related_skills: ["ppt-effect-studio", "ppt-master", "html-ppt", "guizang-ppt-skill", "dashi-ppt", "huashu-design", "codex-ppt", "nature-paper2ppt", "nature-image2ppt", "powerpoint", "baoyu-infographic", "diagram-design", "hallmark", "better-typography", "better-motion"]
---

# PPT Director（PPT 总导演 v0.2.3）

从一句需求到可交付 deck 的总控层。只做四件事：

1. **定内容**：一页一个主张，每个硬数字有来源。
2. **选视觉**：从 11 套视觉系统（E01–E10 + V11）或外部系统中选一套，先看真实样张。
3. **路由引擎**：可编辑 PPTX、HTML、单文件、图片版，各走各的成熟引擎。
4. **验收交付**：10 项硬门，不过门不交付。

> 本 skill **不重写**任何现有 PPT 引擎。它是决策层和验收层；具体生产交给 `ppt-master` / `html-ppt` / `guizang-ppt-skill` / `dashi-ppt` / `huashu-design` / `codex-ppt` / `ppt-effect-studio`。

## 总控边界（director-only）

`metadata.role: director`。本 skill 只做定内容、选视觉、路由、验收，不生产页面。

- **只写差异。** 引擎已有的流程、命令、版式、参数，本 skill 只写「交给 X，路径见 `references/04-engine-routing.md`」，不复制正文。复制会分叉，改一处漏一处。
- **路径可移植。** 本 skill 内部一律用相对路径；外部引擎与数据目录用环境变量（见 README 的 Paths 表）。示例中的 `<...>` 是占位符，不写作者本机绝对路径。
- **触发词不抢。** 用户点名引擎，或只要 HTML / 单文件 / 论文 / 扫描图 / 效果 / 图表时，直接路由，不经过 director。
- **未验证要标。** 没跑过的命令、参数、字段写「未验证」，不拿描述当结果。
- **不碰底层。** 不改 `ppt-master` 的 SVG/XML，不改 `ppt-effect-studio` 的动画 XML；`python-pptx` 只用于引擎未覆盖的精确版式或回读，不手写一套生成器去替代完整引擎。

---

## When to Use

- 用户要**一套完整 deck**，且交付形态未定，或要选型/比较路线
- 用户问「这个需求该走哪个引擎 / 用哪套视觉 / 能不能交付」
- 用户有一套旧 deck，要重做视觉、换风格、修数字，并要一次验收
- 用户要在「可编辑 PPTX / HTML 演示 / 单文件分享 / 图片版」之间做选择
- 用户要给一套 deck 做整体动效节奏与视觉验收

## When Not to Use

- 用户点名引擎（「用 ppt-master」「用 guizang」）→ 直接走该引擎，不经过 director
- 只要一种产物（HTML / 单文件 / 论文 PPT / 扫描件还原 / 效果注入 / 图表 / 信息图）→ 直接走对应引擎
- 只改一个错别字、只导一个 PDF → 直接走对应引擎
- 生产级 Web App、需要后端的系统
- 纯动画长片 / 宣传片 → `huashu-design` 的动画线
- 只要一张图 / 一张海报 → 不走 deck 流程

---

## 10 条铁律

1. **先定说什么，再定长什么样。** 没有 `storyboard.md` + `fact-ledger.md`，不许开工做页。
2. **一页一个主张。** 标题必须能独立成句；一页推两个结论就拆页。
3. **每个硬数字都要有 F-id。** 页面上的数字必须在 `fact-ledger.md` 里有来源、命令、口径、检查时间；旧 deck 的数字一律视为历史快照。
4. **每页必须有视觉锚点。** 真实截图 / 架构图 / KPI 卡 / 真实照片 / 矢量图标；禁止纯文字白框线框稿。
5. **先看 1600×900 全分辨率，再看联系表。** 缩略图上的小字重叠多为伪影，不能当返工依据。
6. **一套 deck 只用一个主节奏。** `waves` / `cascade` / `morph` / `none` 四选一；不混用。
7. **不编造。** 没查到的写「未核实」，没有的数字留空或删页；不许拿旧数字凑。
8. **承诺可编辑就必须可编辑。** 文本、图表、形状要能改；图片版 deck 必须提前说明「每页是图」。
9. **不抄模板的低质内容。** 只借骨架、栅格、层级、配色比例；不抄校徽、作者水印、占位文案、假导航。
10. **不到「可存」不进正式库。** 先给用户看样张/成品；用户说「可存」才保存正式 `.pptx` 或沉淀效果。

---

## 四个 Gate

| Gate | 何时 | 产出 | 不通过 |
|---|---|---|---|
| **G0 Brief** | 开工前 | `brief.md` | 受众/交付物/页数不清 → 先问，不做 |
| **G1 叙事与事实** | 写页之前 | `storyboard.md` + `fact-ledger.md` | 数字无来源、一页多主张 → 回炉 |
| **G2 视觉系统** | 批量生产前 | 2–3 套 × 2 页 1600×900 样张 | 方向不对 → 重选，不批量 |
| **G3 验收** | 交付前 | `qa-report.md` + 成品 | 任一硬门失败 → 不交付 |

### G0 · Brief（一次问全）

至少确认：受众、场合/时长、语言、交付物、页数、必含、必避、品牌资产、截止时间。

默认值（用户没说时）：
- 交付物：**可编辑 PPTX**
- 页数：10–14 页
- 语言：跟随用户
- 视觉：先按内容气质推荐 2 套，不替用户拍板
- 动效：`waves`

### G1 · 叙事与事实

1. 写一句话主线（throughline）。
2. 列 10–14 个页角色，每页一个 claim。
3. 给每页指定：证据 F-id、视觉锚点、版式族、动效波次。
4. 所有硬数字进 `fact-ledger.md`；当天重测。
5. 用户确认后再做视觉样张。

### G2 · 视觉系统

- 普通 deck：从 11 套视觉系统中选 **2 套**，每套出 **2 页**真实样张。
- 品牌级 / 高 stakes：**3 套 × 2 页**，或走 `huashu-design` 三方向硬门。
- 样张必须 1600×900 全分辨率，不用缩略图代替。
- 用户选定一套后，才批量生产其余页。

### G3 · 验收

跑 `references/06-quality-gates.md` 的 10 项硬门；用 `templates/qa-report.md` 记录。全部 Pass 才交付。

---

## 默认路由

| 用户信号 | 走谁 | 默认产出 |
|---|---|---|
| 「做个 PPT / PPTX / 答辩 / 汇报 / 要能改」 | `ppt-master` | 可编辑 `.pptx` |
| 「网页演示 / 能点的 / 演讲者模式 / 36 主题」 | `html-ppt` | HTML deck |
| 「单文件 / 杂志风 / 瑞士风 / 发布会 / 观众屏」 | `guizang-ppt-skill` | 单文件 HTML |
| 「快速多方案 / 每页 3 个版 / 浏览器里改」 | `dashi-ppt` | HTML + PPTX/PDF |
| 「品牌级 / 要方向 / 不像 AI 做的」 | `huashu-design` | HTML → PDF/PPTX |
| 「只要视觉统一 / 不用改字 / 文章转 deck」 | `codex-ppt` | 图片版 `.pptx` |
| 「用效果 N / 注动效 / 复审效果库」 | `ppt-effect-studio` | 效果复用 / 动效版 |
| 已有 PPTX，只改内容/加页/加动画 | `ppt-master` Edit Native PPTX | 保留原设计的新 `.pptx` |

**默认值**：用户只说「做个 PPT」→ `ppt-master` 可编辑 PPTX。不要默认做 HTML，也不要把「PPT」理解成图片版。

详细路由、命令和坑见 `references/04-engine-routing.md`。

---

## 11 套视觉系统（默认库 + V11）

| ID | 名称 | 气质 | 切换/入场 | 适合 |
|---|---|---|---|---|
| E01 | 墨蓝斜切 | 建筑电影感、稳 | Morph 0.85s + 45ms cascade / 24 波 | 项目介绍、年度汇报、技术评审 |
| E02 | 墨绿聚光 | 森系、聚焦 | push + 50–55ms / 18 波 | 品牌故事、生态、单一重点 |
| E03 | 砖红三幕 | 人文、画册 | gallery + 50–55ms / 18 波 | 发展历程、人物、文化 |
| E04 | 曜石金菱形 | 奢华、几何 | warp + 50–55ms / 18 波 | 高端提案、品牌发布 |
| E05 | 冷钢双幕 | 理性、对比 | doors + 50–55ms / 18 波 | A/B 对比、方案取舍 |
| E06 | 暖沙大数字 | 温暖、纪实 | pageCurlSingle + 50–55ms / 18 波 | 成果、增长、人物 |
| E07 | 雾霾蓝胶囊 | 极简、产品 | pan + 50–55ms / 18 波 | 产品功能、流程 |
| E08 | 深海宽银幕 | 电影、冲击 | reveal + 50–55ms / 13 波 | 发布会、开场、愿景 |
| E09 | 石墨 KPI | 数据驾驶舱 | prism + 50–55ms / 18 波 | 数据汇报、运营复盘 |
| E10 | 暖灰网格 | 建筑、克制 | Morph 0.85s + 45ms cascade / 24 波 | 建筑、空间、极简致谢 |
| V11 | 纸感编辑 | 编辑感、人文、技术 | fade 0.5 / push 0.75 / reveal 0.9 + waves 0/300/600ms / 25 波 | 产品宣传、技术深度讲解、案例集、行业报告 |

选择规则、卡片字段、样张路径见 `references/02-visual-systems.md`；V11 的完整生产规则见 `references/08-paper-editorial.md`。

> 表里的 `cascade` 是**样张自带动效签名**，不是交付时必须照搬；生产按下面「动效语法」选一个主节奏，全 deck 不混用。

**默认不选 E09**，除非内容真的是 KPI 驾驶舱。**E04 只用于高端提案**，内部周报会用力过猛。

---

## 动效语法（四选一）

| 节奏 | 参数 | 预算 | 适用 |
|---|---|---|---|
| `waves`（默认） | 0 / 300 / 600ms | 普通页 ≤1.5s，复杂页 ≤2.5s，≤25 效果 | 汇报、答辩、课程 |
| `cascade` | 45ms 或 50–55ms 步长，13–24 波 | ≤1.6s，≤24 个不同延迟 | 发布会、开场、视觉演示 |
| `morph` | 0.85s/次 | 只给 3–5 个连续页 | 章节连续变形 |
| `none` | 无 | — | 打印 / PDF / 静态阅读 |

详细注入与回读见 `references/05-motion-grammar.md`。

---

## 页面切换（不是入场）

十套效果各有一个**切换签名**：Morph / push / gallery / warp / doors / pageCurl / pan / reveal / prism。一套 deck 只用一个家族；不要十合一。

| 家族 | 时长 | 语义 | 用于 |
|---|---:|---|---|
| `fade` | 0.50s | 纸页翻过去 | 封面、纸页续页 |
| `push` | 0.75s | 推开纸页，进入新章节 | 纸页章节首屏 |
| `reveal` | 0.90s | 幕布揭开，证据登场 | 黑页主张 / 数据 / 收尾 |

V11 用这三条语法；**不用 Morph**，因为页面没有跨页 `!!` 同名对象，Morph 会退化成 fade。完整十套切换 XML、COM 常量与旧版兼容见 `references/10-transition-grammar.md`；真实生产记录见 `references/09-production-runbook.md`。

---

## 10 项验收硬门

| # | 门 | 一句话检查 |
|---|---|---|
| Q1 | 事实 | 每个数字有 F-id、命令、口径、当天时间 |
| Q2 | 单页主张 | 标题能独立成句，一页只推一个结论 |
| Q3 | 视觉锚点 | 每页有截图/架构图/KPI/真实图，不是纯文字 |
| Q4 | 层级 | 标题 > 主张 > 正文 > 注释，≤3 级 |
| Q5 | 不溢出 | 1600×900 全分辨率逐页看；COM 排除 `!!` 装饰 |
| Q6 | 对比度 | 正文 ≥4.5:1；深底用 `ACCENT_DARK` |
| Q7 | 节奏 | 相邻页版式不雷同，至少 2 种页型 |
| Q8 | 动效 | 单页波次/时长/效果数在预算内，全 deck 一个节奏 |
| Q9 | 可编辑 | 承诺 PPTX 就文本框可改；图片版要明说 |
| Q10 | 交付 | 能打开、页数对、字体回退可读、讲稿/源文件齐 |

详细检查方法见 `references/06-quality-gates.md`。

---

## 工作流（可直接照做）

1. **G0**：用 `templates/brief.md` 写 `brief.md`；缺关键项只问一次，问全。
2. **G1**：用 `templates/fact-ledger.md` 建账；用 `templates/storyboard.md` 写 10–14 页；确认后进 G2。
3. **G2**：按 `references/02-visual-systems.md` 选 2–3 套；每套出 2 页 1600×900 样张；用户选定。
4. **生产**：按 `references/04-engine-routing.md` 选引擎；把 `storyboard.md` 作为唯一内容源；不要另写一套文案。
5. **动效**：按 `references/05-motion-grammar.md` 选一个入场节奏；用 `ppt-effect-studio` 的 `inject_motion.py` 注入。V11 再跑 `apply_transitions.py` 写 `fade/push/reveal` 三语法，见 `references/10-transition-grammar.md`。
6. **G3**：跑 `scripts/deck_lint.py` + 10 项硬门 + 全分辨率逐页看；写 `qa-report.md`。
7. **交付**：按 `references/07-delivery.md` 打包；给路径、页数、格式、已知限制；不把未验证的说成已验证。

---

## 文件地图

```text
ppt-director/
  SKILL.md
  README.md
  README.en.md
  LICENSE
  CHANGELOG.md
  CONTRIBUTING.md
  SAFETY.md
  SECURITY.md
  THIRD_PARTY_NOTICES.md
  AGENTS.md
  RELEASING.md
  .editorconfig
  .github/
    ISSUE_TEMPLATE/
    pull_request_template.md
    workflows/ci.yml
  references/
    01-brief-and-facts.md
    02-visual-systems.md
    03-storyboard.md
    04-engine-routing.md
    05-motion-grammar.md
    06-quality-gates.md
    07-delivery.md
    08-paper-editorial.md
    09-production-runbook.md
    10-transition-grammar.md
  templates/
    brief.md
    fact-ledger.md
    storyboard.md
    deck.json
    qa-report.md
  scripts/
    deck_lint.py
    check_release.py
    build_release.py
    export_slides.ps1
    check_overflow.ps1
    read_transitions.ps1
  examples/
    README.md
```

数据与产物默认放：
- 效果母版：`$PPT_EFFECT_HOME/library/effects/效果1..10`
- 效果样张：`$PPT_EFFECT_HOME/exports/v10b/sheets`
- deck 产物：`$DECK_DIR/<deck-name>/`

**产物默认放项目目录。** 不要写系统目录；需要写用户家目录或系统路径时先确认。

---

## 与现有 skill 的关系

- `ppt-effect-studio`：效果库、动效注入、库复审。**不废弃**；新 skill 是入口。
- `ppt-master`：原生可编辑 PPTX 引擎。**不改**；只调用它的路由。
- `html-ppt` / `guizang` / `dashi`：HTML 引擎。**不改**；按信号路由。
- `huashu-design`：品牌级方向探索。**只在品牌级项目调用**，不每套 deck 都走三方向。
- `codex-ppt`：图片版 deck。**只在接受整页图片时调用**。
- `nature-paper2ppt`：论文/组会/文献汇报专用；输入必须是论文，不是普通主题。
- `nature-image2ppt`：截图/扫描 PDF/图片型 PPTX 还原专用；只调它的 CLI，不自己做对象级还原。
- `powerpoint`：低层 python-pptx 工具箱；只在脚本批量/读改/渲染时用，不用它替代 `ppt-master` 的完整设计流程。
- `baoyu-infographic` / `diagram-design`：素材层；分别出信息图、架构/流程图，不产 deck。
- `hallmark` / `better-typography` / `better-motion`：质量与规则参考；不是 PPT 引擎，不参与路由，只借 Floor/字法/动效数值。

---

## 借鉴规则（不是引擎）

以下 skill 不参与路由，不给 deck 生产页面；只借它们的**判断标准**。冲突时，PPT 引擎的实测参数优先。

| 来源 | 借什么 | 不借什么 | 入口 |
|---|---|---|---|
| `hallmark` | 版式 Floor、留白下限、信息密度检查 | 它的 Web 组件与页面模板 | `$HALLMARK_HOME/SKILL.md` |
| `better-typography` | 字阶、行高、CJK 标点与断行、正文最小字号 | 它的网页 font-feature 配置 | `$BETTER_TYPOGRAPHY_HOME/SKILL.md` |
| `better-motion` | 动效预算、节奏纪律、何时不该动 | 它的 CSS/JS 实现 | `$BETTER_MOTION_HOME/SKILL.md` |
| `diagram-design` | 节点数上限、正交连线、标签不压线 | 它的 HTML/SVG 交付物 | `$DIAGRAM_DESIGN_HOME/SKILL.md` |
| `huashu-design` | 反 AI slop 清单、品牌级三方向硬门 | 它的 HTML 生产线 | `$HUASHU_HOME/SKILL.md` |

**规则只借判断，不借代码。** 不把 Web 的 px 直接换成 pt，不把 CSS easing 写进 PPTX；PPTX 的数值以 `05-motion-grammar.md` 与引擎实测为准。

---

## 常见失败模式

| 失败 | 原因 | 修法 |
|---|---|---|
| 10 套效果被当成 10 种动画 | 只看到切换名，没看视觉皮肤 | 用 `references/02-visual-systems.md` 的卡片按气质/密度选 |
| 页面数字和源码对不上 | 沿用旧 deck 快照 | 回 G1 重测，旧数字标 historical |
| 缩略图看着溢出，全分辨率没事 | 把联系表伪影当裁切 | 回 1600×900 逐页看 |
| 动画很花但读者不知道看哪 | 没有叙事，只有 cascade | 换 `waves`，按「先看什么、后看什么」重排 |
| 承诺可编辑，交付是图片 | 选错引擎 | 回 G0 确认交付物；要改字走 `ppt-master` |
| 视觉方向做完才被否 | 跳过 G2 样张 | 先出 2 页，用户选定再批量 |
| 十套切换混在一套 deck | 把「十案例」当「十动画」 | 一套只用一个家族；V11 用 fade/push/reveal |
| Morph 不生效 | 页面没有跨页 `!!` 同名对象 | 不要硬上；换 fade 或 push |

---

## 版本

- 0.1.0：骨架；4 gates；10 套视觉卡；引擎路由；10 项硬门；`deck_lint.py`。
- 0.1.1：补 `metadata.role: director`；收窄触发词；补新增引擎路由、同名文件与跨引擎动效参数坑。
- 0.2.0：吸收 16 个 PPT 相关 skill 的差异；新增 V11 纸感编辑视觉系统与 `references/08-paper-editorial.md`；补「借鉴规则」；`deck_lint.py` 接受 `V01–V99`；用一个 13 页产品 deck 完成首个真实试点（PASS / 0 errors / 0 warnings）。
- 0.2.1：补 COM 导出/回读的 ASCII 路径规则与大字号 `BoundHeight` 误报判断；补封面 550ms 回读说明。
- 0.2.2：吸收十套效果的切换签名；新增 `references/10-transition-grammar.md` 与 `references/09-production-runbook.md`；V11 落成 `fade/push/reveal` 三语法，一个 13 页产品 deck 已实测（314 动画不变；切换 fade 5 / push 3 / reveal 5）。
- 0.2.3：发布工程；新增双语 README、`SAFETY.md`、`THIRD_PARTY_NOTICES.md`、`AGENTS.md`、`RELEASING.md`、GitHub issue/PR 模板与 CI；新增 `scripts/check_release.py` 与 `scripts/build_release.py`。无工作流行为变化。
- 1.0.0（计划）：三个不同场景试点通过后发布。
