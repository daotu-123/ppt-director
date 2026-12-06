# 01 · Brief 与事实台账

> 这一份解决两件事：开工前问全，写页前把数字钉死。

---

## 1. Brief：一次问全，不边做边问

用 `templates/brief.md`。最少确认 9 项：

| 项 | 为什么要问 | 默认 |
|---|---|---|
| 标题 | 决定封面与文件命名 | 无，必须给 |
| 一句话目标 | 决定取舍；写不出就是没想清 | 无，必须给 |
| 受众 | 决定信息密度、术语、语气 | 无，必须给 |
| 场合 / 时长 | 决定页数与讲稿详略 | 10–14 页 / 10–15 分钟 |
| 语言 | 决定文案与字体 | 跟随用户 |
| 交付物 | 决定引擎：PPTX / HTML / 图片 / PDF | 可编辑 PPTX |
| 页数 | 决定 storyboard 规模 | 10–14 |
| 必含 / 必避 | 决定内容边界 | 无 |
| 品牌资产 | 决定真实 logo / 产品图 / UI / 色板 | 无则用诚实占位 |

补充：截止时间、比例（16:9 / 4:3 / 竖屏）、模板、禁用元素、是否需要讲稿/备注。

### 只问一次

把问题做成一个清单，等用户批量答完再动。不要「问一个 → 做一点 → 再问一个」。如果用户说「你看着办」，把假设写进 `brief.md` 的 `Assumptions`，不要静默替用户决定。

### 交付物歧义

用户说「PPT」时，默认 **可编辑 PPTX**。只有以下信号才改成 HTML：

- 「网页演示 / 能点的 / 浏览器打开 / 演讲者模式」
- 「单文件 / 发链接 / 杂志风 / 瑞士风」
- 「不用改字，只要好看」

只有以下信号才改成图片版：

- 「每页一张图 / 视觉统一 / 不用改」
- 「文章转 deck / 报告转 deck」

---

## 2. 事实台账：每个硬数字都要有出生证明

用 `templates/fact-ledger.md`。字段：

| 字段 | 含义 |
|---|---|
| `ID` | `F01`、`F02`…；页面引用它 |
| `claim` | 这个数字要证明什么 |
| `value` | 实际值；必须和页面一致 |
| `scope` | 口径：含/不含 tests、是否含基础设施路由、是否去重 |
| `source` | 文件路径 / URL / 命令 |
| `checked_at` | 检查日期，精确到日 |
| `owner` | 谁负责复核（可选） |

### 台账格式

`deck_lint.py` 只识别**第一列是 `Fxx` 的 Markdown 表格行**；用列表或自由段落写的台账会被当成 0 条事实。模板见 `templates/fact-ledger.md`。

### 规则

1. **页面上的每个数字必须有 F-id。** storyboard 里写 `evidence: [F01, F02]`。
2. **没有命令/来源的数字，不许进 deck。** 包括「约」「左右」「超过」。
3. **旧 deck 的数字一律是历史快照。** 复用旧 deck 时，先搜出所有数字，逐条重测；对不上就改或删。
4. **口径必须写清。** 「49 个文件」是含 tests 还是不含？「94 条路由」是装饰器还是 README 路由表？不写清就是耍流氓。
5. **外部事实必须给 URL + 原文摘录 + 访问日期。** 优先官方文档 / 官方博客 / 标准；不要用记忆代替搜索。
6. **不确定就写「未核实」。** 不允许编一个看起来合理的数。

---

## 3. 常用测量命令（Windows / git-bash）

> 以下命令在项目根目录执行；路径按实际项目改。结果是示例，交付当天必须重跑。

### 3.1 文件数与行数

```bash
# 后端 Python 文件数（不含 tests）
find server -name '*.py' -not -path '*/tests/*' | wc -l

# 后端 Python 行数（不含 tests）
find server -name '*.py' -not -path '*/tests/*' -print0 | xargs -0 wc -l | tail -1

# 全部 Python（含 tests）
find . -name '*.py' -not -path './.venv/*' -not -path './node_modules/*' | wc -l
find . -name '*.py' -not -path './.venv/*' -not -path './node_modules/*' -print0 | xargs -0 wc -l | tail -1

# 前端源文件数与行数
find web/src -type f \( -name '*.ts' -o -name '*.tsx' -o -name '*.vue' -o -name '*.js' -o -name '*.css' \) | wc -l
find web/src -type f \( -name '*.ts' -o -name '*.tsx' -o -name '*.vue' -o -name '*.js' -o -name '*.css' \) -print0 | xargs -0 wc -l | tail -1
```

### 3.2 测试

```bash
# 收集数（不要用 tail -1 抓 summary，warnings 会淹）
pytest --collect-only -q

# 实跑
pytest -q

# 只数测试函数（另一种口径）
rg -c '^\s*def test_' tests | awk -F: '{s+=$2} END {print s}'
```

注意：`collected`、`passed`、`skipped` 是三个不同口径。页面写「582 项测试」时，要说明是收集还是通过。

### 3.3 路由 / 接口

```bash
# FastAPI 路由装饰器总数
rg -o '@(app|router)\.(get|post|put|delete|patch)' server | wc -l

# 按方法拆
rg -o '@(app|router)\.(get|post|put|delete|patch)' server | sed 's/.*\.//' | sort | uniq -c
```

注意：装饰器数 ≠ 业务路由数。要把 `/health`、`/metrics`、`/api/auth/token` 等基础设施路由单独算，并在口径里写清。

### 3.4 Android JsBridge

```bash
rg -c '@JavascriptInterface' android/app/src/main/java
```

### 3.5 备份 / 数据

```bash
find backups -maxdepth 2 -type f | wc -l
du -sh backups
```

「30 份备份」这类数字，要说明是目录数、文件数还是快照数。

---

## 4. 外部事实

| 类型 | 首选来源 | 不要用 |
|---|---|---|
| 软件版本 / API | 官方文档、官方 changelog | 第三方博客、记忆 |
| 产品规格 | 官网规格页、press kit | 电商页面、评测 |
| 标准 / 法规 | 标准原文、政府/组织官网 | 二手解读 |
| 论文 | DOI / 期刊页 / arXiv | 论文摘要站 |
| 价格 | 官方定价页 | 比价站（除非说明） |

记录格式：

```markdown
### F12 · Gemini 3 Pro 发布状态
- value: 已发布
- source: https://official.example/... （访问 2026-12-06）
- quote: "…"
- scope: 截至 2026-12-06，官方页面
```

搜不到或结果矛盾 → 写「未核实」，并在 storyboard 里删掉这个数字或改成定性表述。

---

## 5. 旧 deck 复用检查

复用旧 deck 时按顺序做：

1. 导出全部文本（`python-pptx` 或 COM）。
2. 用正则抓数字：`\d[\d,\.]*%?`。
3. 每个数字回 `fact-ledger.md` 找 F-id；找不到就重测。
4. 对不上：改数字 / 改口径 / 删页；不要保留「大概对」的旧数字。
5. 在 `qa-report.md` 里记：哪些数字改了，旧值是什么，新值是什么。

**示例（格式示例，数值仅演示，不是对外事实）**：

| ID | claim | value | scope | source | checked_at |
|---|---|---|---|---|---|
| F01 | 后端源文件 | 49 | 不含 tests | `find server -name '*.py' -not -path '*/tests/*' \| wc -l` | 2026-12-06 |
| F02 | 后端行数 | 10,750 | 不含 tests | `wc -l` | 2026-12-06 |
| F03 | 测试收集 | 582 | `pytest --collect-only` | 命令 | 2026-12-06 |
| F04 | JsBridge 方法 | 16 | `@JavascriptInterface` | `rg -c` | 2026-12-06 |

> 这些数会随代码变化；不要把它们当成永久事实，只当格式示例。

---

## 6. 常见坑

| 坑 | 表现 | 修法 |
|---|---|---|
| 把 `collected` 写成 `passed` | 页面说 582 项通过，实际 581 passed + 1 skipped | 写清口径，或写「收集 582，通过 581」 |
| 把装饰器写成业务路由 | 94 个装饰器 vs 73 条 README 路由 | 单列基础设施路由，写清定义 |
| 含 tests / 不含 tests 混用 | 80 文件 vs 49 文件 | 两个数都给，或统一口径 |
| 旧 deck 直接复用 | 71 文件 / 12,522 行 vs 当前 49 / 10,750 | 交付当天重测 |
| 外部事实靠记忆 | 版本号/发布时间错 | 搜索 + 官方来源 + 日期 |
| 数字四舍五入过度 | 10,750 写成 1.1 万 | 保留原值，或明确「约」 |
