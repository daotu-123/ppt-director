# 02 · 视觉系统卡

> 10 套效果不是 10 种动画，是 10 种 **视觉皮肤 + 切换签名**。V11 是第 11 套，属于纸感编辑方向，规则独立见 `08-paper-editorial.md`。
>
> 选型顺序：**气质 → 信息密度 → 切换是否服务叙事**。不按「最新 / 最花」选。
>
> 卡片里的 `entrance` 是**样张自带的动效签名**，不是生产时必须照搬。生产按 `05-motion-grammar.md` 选一个主节奏：用 `waves` 时保留样张切换、入场改三波；用 `cascade` 时按卡片的 45ms / 50–55ms 步长。无论选哪个，全 deck 只用一个节奏。

---

## 1. 视觉卡（E01–E10 + V11）

### E01 · 墨蓝斜切

```yaml
id: E01
name: 墨蓝斜切
mood: [稳重, 电影感, 技术, 建筑]
palette: inkblue + warm paper
motif: diagonal-viewport
density: medium
transition: morph 0.85s
entrance: cascade-45ms
waves_max: 24
best_for: [项目介绍, 年度汇报, 技术评审, 架构总览]
avoid: [儿童, 轻快消费, 高饱和促销]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果1.png
pptx: $PPT_EFFECT_HOME/library/effects/效果1/效果1.pptx
generator: $PPT_EFFECT_HOME/exports/build_10x10_library.py
```

- 构图：斜切视窗 + 大面积墨蓝 + 暖纸色文字；右侧实景图/设备图作为视窗内容。
- 强项：稳、耐看，适合「项目介绍 + 架构 + 数据」一条线。
- 弱项：45ms cascade 有 24 波，交付前必须登记为 `cascade`，不能假装是 `waves`。
- 默认推荐度：**最高**。不知道选哪套时选它。

### E02 · 墨绿聚光

```yaml
id: E02
name: 墨绿聚光
mood: [自然, 聚焦, 安静, 高级]
palette: forest green + bone
motif: circular-spotlight
density: low-medium
transition: push
entrance: cascade-50ms
waves_max: 18
best_for: [品牌故事, 生态, 单一重点, 人物]
avoid: [高密度表格, 多线程汇报]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果2.png
pptx: $PPT_EFFECT_HOME/library/effects/效果2/效果2.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：圆形聚光把视线压到一个点；适合「一个核心结论 + 一张主图」。
- 强项：留白和焦点控制好，显贵。
- 弱项：信息一多就散；不适合 6 个模块并列。

### E03 · 砖红三幕

```yaml
id: E03
name: 砖红三幕
mood: [人文, 画册, 叙事, 克制]
palette: brick red + warm grey
motif: triptych + timeline
density: medium
transition: gallery
entrance: cascade-50ms
waves_max: 18
best_for: [发展历程, 人物, 文化, 项目复盘]
avoid: [纯数据页, 科技发布会]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果3.png
pptx: $PPT_EFFECT_HOME/library/effects/效果3/效果3.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：三幕横幅 + 时间轴；砖红只用于标签、细线、编号，不铺满。
- 强项：叙事感强，适合「怎么走到今天」。
- 弱项：缩略图上容易显得平淡，必须看 1600×900 全分辨率再判断。

### E04 · 曜石金菱形

```yaml
id: E04
name: 曜石金菱形
mood: [奢华, 几何, 高端, 发布会]
palette: obsidian + muted gold
motif: diamond-bloom + quadrants
density: medium
transition: warp
entrance: cascade-55ms
waves_max: 18
best_for: [高端提案, 品牌发布, 限量产品]
avoid: [内部周报, 招聘, 教学课件]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果4.png
pptx: $PPT_EFFECT_HOME/library/effects/效果4/效果4.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：菱形中心绽放 + 四象限。
- 强项：贵气、记忆点强。
- 弱项：用力过猛；普通汇报会显得「包装大于内容」。

### E05 · 冷钢双幕

```yaml
id: E05
name: 冷钢双幕
mood: [理性, 对比, 工业, 冷静]
palette: steel blue + concrete
motif: double-doors
density: medium-high
transition: doors
entrance: cascade-50ms
waves_max: 18
best_for: [A/B 对比, 方案取舍, 前后对照, 竞品分析]
avoid: [单线叙事, 温情故事]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果5.png
pptx: $PPT_EFFECT_HOME/library/effects/效果5/效果5.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：对开推拉门，左右两幕。
- 强项：对比关系一眼看懂。
- 弱项：没有对比内容时会空；不要为了用而用。

### E06 · 暖沙大数字

```yaml
id: E06
name: 暖沙大数字
mood: [温暖, 纪实, 成长, 人物]
palette: warm sand + charcoal
motif: giant-number-parallax
density: low-medium
transition: pageCurlSingle
entrance: cascade-50ms
waves_max: 18
best_for: [成果, 增长, 人物故事, 年度回顾]
avoid: [严肃审计, 法律合规]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果6.png
pptx: $PPT_EFFECT_HOME/library/effects/效果6/效果6.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：大数字视差推进 + 侧图滑入。
- 强项：数字有情绪，适合「一年做了多少」。
- 弱项：数字必须真实；大数字会把假数据放大。

### E07 · 雾霾蓝胶囊

```yaml
id: E07
name: 雾霾蓝胶囊
mood: [极简, 产品, 轻盈, 现代]
palette: haze blue + off-white
motif: capsule-window + flow
density: low
transition: pan
entrance: cascade-50ms
waves_max: 18
best_for: [产品功能, 流程, SaaS, App]
avoid: [大段文字, 学术答辩]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果7.png
pptx: $PPT_EFFECT_HOME/library/effects/效果7/效果7.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：胶囊视窗横竖变形 + 流图。
- 强项：轻、干净，适合产品页。
- 弱项：承载信息少；一页讲太多会空。

### E08 · 深海宽银幕

```yaml
id: E08
name: 深海宽银幕
mood: [电影, 冲击, 愿景, 发布会]
palette: deep teal + metal
motif: cinemascope-bars
density: low
transition: reveal
entrance: cascade-55ms
waves_max: 13
best_for: [发布会, 开场, 愿景, 关键转折]
avoid: [细节密集页, 表格]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果8.png
pptx: $PPT_EFFECT_HOME/library/effects/效果8/效果8.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：宽银幕黑边拉开、主体抬升。
- 强项：单页冲击力最强，适合做「开场 / 章节幕 / 收尾」。
- 弱项：不适合连续 10 页；会疲劳。

### E09 · 石墨 KPI

```yaml
id: E09
name: 石墨 KPI
mood: [数据, 驾驶舱, 冷静, 运营]
palette: graphite + cobalt
motif: spotlight-card-grid
density: high
transition: prism
entrance: cascade-50ms
waves_max: 18
best_for: [数据汇报, 运营复盘, KPI 总览]
avoid: [非数据主题, 品牌故事, 教学]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果9.png
pptx: $PPT_EFFECT_HOME/library/effects/效果9/效果9.pptx
generator: $PPT_EFFECT_HOME/exports/build_distinct_2_to_9.py
```

- 构图：大数据 KPI 聚光卡阵。
- 强项：数字多、指标多时效率高。
- 弱项：**默认不选**；最容易像 AI 数据驾驶舱，缺少作者感。

### E10 · 暖灰网格

```yaml
id: E10
name: 暖灰网格
mood: [建筑, 克制, 空间, 极简]
palette: warm grey + terracotta
motif: golden-grid
density: medium
transition: morph 0.85s
entrance: cascade-45ms
waves_max: 24
best_for: [建筑, 空间, 极简致谢, 设计提案]
avoid: [儿童, 高饱和促销, 快节奏发布会]
sample: $PPT_EFFECT_HOME/exports/v10b/sheets/效果10.png
pptx: $PPT_EFFECT_HOME/library/effects/效果10/效果10.pptx
generator: $PPT_EFFECT_HOME/exports/build_10x10_library.py
```

- 构图：建筑黄金网格 + 极简致谢。
- 强项：克制、有秩序，适合设计/建筑/空间。
- 弱项：45ms cascade / 24 波，交付前必须登记。

### V11 · 纸感编辑

```yaml
id: V11
name: 纸感编辑
mood: [编辑感, 克制, 人文, 技术]
palette: warm paper #F2EDE2 + ink #141519 + single purple #6C4DFF
motif: paper-page / black-data-band / editorial-rule
density: medium
transition: fade 0.5 / push 0.75 / reveal 0.9
entrance: waves 0/300/600ms
waves_max: 25
best_for: [产品宣传, 技术深度讲解, 案例集, 行业报告]
avoid: [儿童, 促销, 纯KPI驾驶舱, 重截图产品]
preview: 用你自己的 2 页样张验证；规则见 08-paper-editorial.md
```

- 构图：暖纸底 + 墨黑数据带 + 单一紫色强调；衬线标题、无衬线正文；纸页/黑页交替。
- 强项：像编辑部特稿，能承载规格、对照、案例、长文；比 E01 更暖、更适合中文长句。
- 弱项：需要作者判断；做不好会变成「米色 PPT」；不适合整本黑底或纯 KPI 驾驶舱。
- 生产规则（字号/框高/页型/坑）见 `$PPT_DIRECTOR_HOME/references/08-paper-editorial.md`；切换语法见 `$PPT_DIRECTOR_HOME/references/10-transition-grammar.md`。

### E01–E10 的完整样张路径

```
$PPT_EFFECT_HOME/exports/v10b/sheets/效果1.png
...
$PPT_EFFECT_HOME/exports/v10b/sheets/效果10.png
```

联系表总览：

```
$PPT_EFFECT_HOME/exports/v10b/overview-covers.png
```

> 免责：联系表只用于筛选；判断视觉必须回 **1600×900 全分辨率**。

---

## 2. 选型矩阵

| 内容类型 | 首选 | 次选 | 不选 |
|---|---|---|---|
| 项目介绍 / 技术评审 | E01 | E08 | E04, E09 |
| 品牌故事 / 生态 | E02 | E03 | E09 |
| 发展历程 / 人物 | E03 | E06 | E04, E09 |
| 高端提案 / 发布 | E04 | E08 | E06 |
| A/B 对比 / 方案取舍 | E05 | E01 | E02 |
| 成果 / 增长 / 年度回顾 | E06 | E08 | E09 |
| 产品功能 / 流程 | E07 | E01 | E04, E03 |
| 开场 / 愿景 / 收尾 | E08 | E01 | E09 |
| 数据汇报 / KPI | E09 | E01 | E02, E07 |
| 建筑 / 空间 / 极简 | E10 | E01 | E06, E09 |
| 产品宣传 / 技术深度讲解 / 案例集 | V11 | E01 | E09 |
| 长文 / 行业报告 / 编辑部特稿 | V11 | E03 | E04, E09 |

### 快速判断

1. 这套 deck 是「讲一个故事」还是「摆一堆数据」？
   - 故事 → E01/E02/E03/E06/E08
   - 数据 → E09/E01
2. 有没有强对比？
   - 有 → E05
3. 是不是产品/流程？
   - 是 → E07
4. 是不是高端/发布？
   - 是 → E04/E08
5. 是不是产品宣传 / 技术深度 / 案例集 / 长文？
   - 是 → V11（先看 `08-paper-editorial.md`）
6. 拿不准 → E01。

---

## 3. 外部视觉系统

不是所有 deck 都该用 10 套效果。以下情况用外部系统：

| 系统 | 何时用 | 入口 | 注意 |
|---|---|---|---|
| `html-ppt` 36 主题 | 要网页演示、演讲者模式、快速换主题 | `$HTML_PPT_HOME` | 先看主题索引；不要 36 个随机选 |
| `guizang` 电子杂志 / 瑞士 | 单文件、分享、发布会、杂志风 | `$GUIZANG_HOME` | 瑞士风必须写 `data-layout`，跑校验器 |
| `dashi` 12 主题 | 快速 3+1 方案、浏览器里改 | `$DASHI_HOME/skills/dashi-ppt` | 走 JSON plan；默认 4N 页对比 |
| `huashu` 三方向 | 品牌级、要方向、要不像 AI | `$HUASHU_HOME` | 三方向真实初稿，用户选定再执行 |
| `codex-ppt` 风格库 | 整页图片、视觉统一 | `$CODEX_PPT_HOME/skills/codex-ppt` | 图片版不可逐字编辑 |

外部系统也必须通过本 skill 的 G1 内容台账与 G3 验收。

---

## 4. 反 AI slop（选视觉时同时检查）

不要：

- 紫蓝渐变 + 发光 + 毛玻璃当「科技感」
- emoji 当图标
- 圆角卡片 + 左彩色 border 当「高级感」
- 假 Dashboard / 假 KPI / 假 logo / 假产品图
- 每页都放装饰性 icon
- Inter / Roboto / Arial 当 display 字体（除非品牌本来就用）
- 大段彩色渐变上放小字

要：

- 一个 accent 色贯穿，60-30-10
- 真实截图 / 真实产品图 / 真实 logo
- 留白是构图，不是内容缺席
- 正文 ≥14px（HTML）/ ≥10.5pt（PPTX），对比度 ≥4.5:1
- 一个细节做到 120%，其他 80%

---

## 5. 卡片维护规则

新增一套效果时，必须写全：

```yaml
id: E11
name:
mood: []
palette:
motif:
density:
transition:
entrance:
waves_max:
best_for: []
avoid: []
sample:        # 1600×900 全分辨率 PNG
pptx:          # 可打开的原文件
generator:     # 可复跑的生成器/步骤
```

缺 `sample`、`pptx`、`generator` 任一，不算正式卡；最多算草稿。

每张卡必须能回答：
- 它适合什么内容？
- 它不适合什么内容？
- 它的切换/入场节奏是什么？
- 它在哪一页会用力过猛？

答不出，说明只是「看着好看」，不是可复用视觉系统。
