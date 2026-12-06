# ppt-director

**A director-only skill for [Hermes Agent](https://github.com/NousResearch/hermes-agent).**
It decides what a deck says, which visual system it uses, which engine produces it, and whether it is ready to ship. It does **not** render slides itself.

[English](README.en.md) | 中文

> **0.2.3 public preview.** 这是 developer preview：工作流、文件结构和门定义在 1.0 前仍可能变。需要稳定安装时固定 tag 或 commit。运行本地脚本前先读 [SAFETY.md](SAFETY.md)。

---

## 这是什么

一套完整 PPT 的**总控层**。它只做四件事：

1. **定内容**：一页一个主张；每个硬数字都有来源。
2. **选视觉**：从 E01–E10 + V11 纸感编辑里选一套，先看真实样张。
3. **路由引擎**：可编辑 PPTX、HTML、单文件、图片版，各交给成熟引擎。
4. **验收交付**：10 项硬门，不过门不交付。

它不重写任何 PPT 引擎。生产交给 `ppt-master`、`html-ppt`、`guizang-ppt-skill`、`dashi-ppt`、`huashu-design`、`codex-ppt`、`ppt-effect-studio` 等；本 skill 是决策层和验收层。

## 不是什么

- 不是 PPT 生成器；它不替代 `python-pptx` 或任何版式引擎。
- 不是十套动画模板；E01–E10 是十种**视觉皮肤 + 切换签名**，不是十个可随意混用的动画。
- 不是一键出稿；G0/G1/G2 需要用户确认，G3 需要逐页看全分辨率。
- 不是跨平台已验证；当前主要在 Windows 10/11 + PowerPoint COM 环境跑通。

## 状态

**0.2.3 public preview**。已用一个 13 页产品 deck 做过完整试点：314 条入场动画、`fade/push/reveal` 三语法切换、`deck_lint.py` PASS（0 errors / 0 warnings）。真实样张不随仓库分发，原因见「已知限制」。

兼容性说明：

- 这是 **developer preview**，1.0.0 前可能有破坏兼容性的改动。
- 工作流和 references 与平台无关；COM 辅助脚本只在 Windows + PowerPoint 下验证。
- 第三方引擎的命令与参数会独立变化；本仓库不锁定引擎版本。
- 中英文 README 成对维护；本 preview 若两者不一致，以中文为准。

## 安装

把整个目录放进 Hermes 的 skills 目录，保持目录名 `ppt-director`：

```bash
# 以你的 Hermes skills 根目录为准
cp -r ppt-director "$HERMES_SKILLS_HOME/ppt-director"
```

常见位置：

- Windows：`%USERPROFILE%\.hermes\skills\ppt-director`
- macOS / Linux：`~/.hermes/skills/ppt-director`

然后在会话里加载：

```text
skill_view(name='ppt-director')
```

## 依赖

**必需**

- Python 3.10+
- 一个可用的 PPT 生产引擎。默认推荐 `ppt-master`（可编辑 `.pptx`）。
- `scripts/deck_lint.py` 只用 Python 标准库，不依赖第三方包。

**按需**

| 需求 | 引擎 / skill |
|---|---|
| 可编辑 PPTX、答辩、汇报 | `ppt-master` |
| 网页演示、演讲者模式、36 主题 | `html-ppt` |
| 单文件 HTML、杂志风、瑞士风 | `guizang-ppt-skill` |
| 快速多方案、浏览器改稿 | `dashi-ppt` |
| 品牌级方向探索 | `huashu-design` |
| 整页图片型 PPTX | `codex-ppt` |
| 十套效果母版、入场动效注入 | `ppt-effect-studio` |
| 论文 / 组会 / 文献汇报 | `nature-paper2ppt` |
| 截图 / 扫描 PDF 还原 | `nature-image2ppt` |
| 脚本批量读写 PPTX | `powerpoint` |
| 信息图 / 架构图素材 | `baoyu-infographic` / `diagram-design` |

这些引擎各有自己的许可证与依赖，本仓库不打包它们。

## 路径约定

本 skill 不写死任何作者本机路径。外部引擎和数据目录用环境变量：

| 变量 | 指向 | 何时需要 |
|---|---|---|
| `PPT_DIRECTOR_HOME` | 本 skill 根目录 | 运行 `deck_lint.py`、引用 references |
| `PPT_MASTER_HOME` | `ppt-master` 仓库根目录（含 `.venv` 与 `skills/ppt-master`） | 可编辑 PPTX 路线 |
| `PPT_EFFECT_HOME` | `ppt-effect-studio` | 效果库、动效注入、结构体检 |
| `DECK_DIR` | 你的 deck 工作目录 | 所有产物与中间文件 |

其他可选变量：`HTML_PPT_HOME`、`GUIZANG_HOME`、`DASHI_HOME`、`HUASHU_HOME`、`CODEX_PPT_HOME`、`NATURE_PAPER2PPT_HOME`、`NATURE_IMAGE2PPT_HOME`、`POWERPOINT_HOME`、`BAOYU_INFOGRAPHIC_HOME`、`DIAGRAM_DESIGN_HOME`、`HALLMARK_HOME`、`BETTER_TYPOGRAPHY_HOME`、`BETTER_MOTION_HOME`。

示例（bash / PowerShell 均可按自己的 shell 改写）：

```bash
export PPT_DIRECTOR_HOME="/path/to/ppt-director"
export PPT_MASTER_HOME="/path/to/ppt-master"
export PPT_EFFECT_HOME="/path/to/ppt-effect-studio"
export DECK_DIR="/path/to/decks"
```

## 快速开始

1. 复制模板到工作目录：

```bash
mkdir -p "$DECK_DIR/my-deck"
cp templates/brief.md templates/fact-ledger.md templates/storyboard.md templates/deck.json "$DECK_DIR/my-deck/"
```

2. 填 `brief.md`，再写 `storyboard.md` 与 `fact-ledger.md`。没有这两份，不开工做页。

3. 先跑结构检查（模板本身可复现）：

```bash
python scripts/deck_lint.py templates/deck.json \
  --facts templates/fact-ledger.md \
  --storyboard templates/storyboard.md
```

Windows 上用 `python`；macOS / Linux 上用 `python3`。

4. 按 `references/04-engine-routing.md` 选引擎，先出 2 页 1600×900 样张，用户确认后再批量。

5. 交付前跑 `references/06-quality-gates.md` 的 10 项硬门，并写 `qa-report.md`。

## 10 项硬门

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

## 目录

```text
ppt-director/
  SKILL.md                 # 入口：边界、四个 Gate、路由、铁律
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

## 设计原则

- **先定说什么，再定长什么样。** 没有 storyboard + fact ledger，不做页。
- **只写差异。** 引擎已有的流程、命令、版式不复制；复制会分叉。
- **路径可移植。** skill 自身用相对路径，外部引擎用环境变量，不写作者本机路径。
- **未验证要标。** 没跑过的命令写「未验证」，不拿描述当结果。
- **不碰底层。** 不改引擎的 SVG/XML；`python-pptx` 只用于引擎未覆盖的精确版式或回读。
- **一页一个主张。** 一页推两个结论就拆页。

## 已知限制

- **只有一个真实试点。** 13 页产品 deck 的完整链路跑通过；更多场景仍需验证。
- **真实样张不随仓库分发。** 试点 deck 含第三方产品口径与品牌资产，不适合作为开源示例；`templates/deck.json` 是可独立检查的通用结构示例。
- **E01–E10 的预览图不打包。** 它们由 `ppt-effect-studio` 的效果库生成；没有该库时，先按 `references/02-visual-systems.md` 的文字卡选型。
- **平台验证有限。** Windows 10/11 + PowerPoint COM 路径实测；macOS / Linux 未验证，HTML 路线相对更可移植。
- **引擎版本会变。** 命令与参数以你安装的引擎为准；本仓库不锁定第三方引擎版本。

## 安全

辅助脚本会启动 PowerPoint、打开 deck，并可能改变正在运行的 `POWERPNT.EXE` 状态。它们对 deck 是只读的，但恶意或损坏的文件仍可能在你当前的 PowerPoint 设置下触发宏或外部链接。处理不可信文件前先读 [SAFETY.md](SAFETY.md)；漏洞报告流程见 [SECURITY.md](SECURITY.md)。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。提交 PR 前先跑：

```bash
python scripts/check_release.py
```

## 许可证

MIT。见 [LICENSE](LICENSE)。

---

## English

A full English README is at [README.en.md](README.en.md). It mirrors installation, path variables, the ten gates, repository layout, limitations, and safety.
