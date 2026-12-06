# 05 · 动效语法

> 动效不是装饰。它回答一个顺序问题：**读者先看什么，后看什么。**

---

## 1. 四种节奏，只选一个

| 节奏 | 参数 | 预算 | 适合 | 不适合 |
|---|---|---|---|---|
| `waves`（默认） | 0 / 300 / 600ms | 普通页 ≤1.5s，复杂页 ≤2.5s，≤25 效果（复杂图 ≤32） | 汇报、答辩、课程、正式交付 | 发布会开场（不够炸） |
| `cascade` | 45ms 或 50–55ms 步长，13–24 波 | ≤1.6s，≤24 个不同延迟 | 发布会、开场、视觉演示 | 信息密集的正文页 |
| `morph` | 0.85s/次 | 只给 3–5 个连续页 | 章节连续变形、空间叙事 | 全篇每页 |
| `none` | 无 | — | 打印/PDF/静态阅读 | 需要舞台感的演示 |

### 硬规则

1. **一套 deck 只用一个主节奏。** 不要前 5 页 `waves`、后 5 页 `cascade`。
2. **`morph` 是转场，不是入场节奏。** 可以 `waves + morph`（入场 waves，页间 morph），但不能 `cascade + waves`。
3. **同一页不混两种入场节奏。**
4. **动画超过预算 = 返工。** 不是「看起来还行」就过。

---

## 2. `waves`：三波

```
第 0 波  0ms     背景 / 整版底色 / 大图
第 1 波  300ms   标题 / 视觉主体 / 大数字 / 强调线
第 2 波  600ms   正文 / 卡片 / 注释 / 其余装饰
```

- 同波同延迟；不要 `base + i*70ms` 把 20 个元素排到 1.5s 以后。
- 并列卡片必须同波；叙事卡片才允许每卡 1s 一组。
- 封面：背景 0ms → 标题/视觉 300ms → 副标题/信息 550ms。
- 目录：标题 300ms；第 i 项 `350 + i*220ms`；超过 6 项改两列同波，不要排到 2.5s。

### 适合

- 99% 的汇报/答辩/课程。
- 信息层级清楚，读者知道先看哪。
- 普通页总时长 ≤1.5s，复杂图表页 ≤2.5s。

---

## 3. `cascade`：阶梯

```
第 i 个元素：100ms + i*45ms（E01/E10）
第 i 个元素：100ms + i*50~55ms（E02–E09）
```

> `inject_motion.py --rhythm uniform` 的实际阶梯是 `60 + i*stagger_ms`；母版 `build_10x10_library.py` 才是 `100 + i*45`。要复刻母版用生成器；用注入脚本就按 60ms 起跳算，别把两种基线混说。

- E01/E10：45ms，最多 24 波，整页约 1.55s。
- E02–E09：50–55ms，13–18 波，整页约 1.0–1.5s。
- 只用于「视觉演示 / 开场 / 发布会」；正文页用它会显得躁。
- 交付前必须在 `deck.json` 的 `motion_rhythm` 里写 `cascade`，不能假装是 `waves`。

### 适合

- 封面、章节幕、产品发布、单页高冲击。
- 一页 8–15 个元素，逐个亮起有节奏。

### 不适合

- 一页 20+ 个元素：最后几个会等到 1.5s 以后，读者已经走神。
- 信息密集的表格/架构图：应该用 `waves` 分三层。

---

## 4. `morph`：连续变形

- 0.85s/次；只给 3–5 个连续页。
- 用于：同一对象跨页移动/放大/变形；章节之间的空间连续。
- 需要 `!!` 同名对象；否则 Morph 找不到配对，会退化成淡入。
- 不要全篇每页 Morph：会晕，且暴露「为了动而动」。

### 回读

Morph 藏在 `mc:AlternateContent` 的 `p159:morph` 里；`find(qn("p:transition"))` 会漏报。

- COM：`EntryEffect=3954`，`Duration≈0.85`。
- fade：`EntryEffect=3849`，`Duration=0.5`。
- push：`EntryEffect=3854`，`Duration=0.75`。
- reveal：`EntryEffect=3895`，`Duration=0.9`。
- `deck_intake.py` 会输出 `切换：{morph:...}`。

### 4.1 页面切换不是入场节奏

十套效果各自有一个**切换签名**（Morph / push / gallery / warp / doors / pageCurl / pan / reveal / prism），完整 XML、时长、COM 常量与兼容写法见 `$PPT_DIRECTOR_HOME/references/10-transition-grammar.md`。这里只记生产规则：

- 一套 deck 只用一个切换家族；可以像 V11 一样用 2–3 个**同族**切换表达语义，不要十合一。
- V11 的语法：`fade 0.5s`（纸页续页 / 封面）→ `push 0.75s`（纸页开新章节）→ `reveal 0.9s`（黑页证据登场）。
- V11 不用 Morph：没有跨页 `!!` 同名对象，Morph 会退化成 fade。
- 切换写入用 `ppt-master` 的 `pptx_transitions.py`，不要手改 XML；示例 deck 的映射脚本是 `$DECK_DIR/example-deck/apply_transitions.py`（按你的页数改 `PAGE_MAP`）。

---

## 5. 注入命令

用 `ppt-effect-studio` 的脚本，借 `ppt-master` 的 venv：

```bash
# 三波（默认）
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/templates/inject_motion.py" \
  --src in.pptx --dst out.pptx --rhythm waves --max-effects 25

# 阶梯（cascade）：45ms（E01/E10）或 55ms（E02–E09）
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/templates/inject_motion.py" \
  --src in.pptx --dst out.pptx --rhythm uniform --stagger-ms 45 --max-effects 24

# 目录页
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/templates/inject_motion.py" \
  --src in.pptx --dst out.pptx --rhythm waves --layout toc

# 指定页 Morph
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/templates/inject_motion.py" \
  --src in.pptx --dst out.pptx --rhythm waves --morph-slides 2,5,9
```

> 路径/参数以 `ppt-effect-studio` 当前版本为准；先 `skill_view(name='ppt-effect-studio')`。

---

## 6. 校验

### 6.1 结构体检

```bash
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/scripts/deck_intake.py" out.pptx --scan-placeholders
```

看：

- 页数 / 版式
- 出界文字 / 占位词
- 动画波次直方图
- 单页超预算
- 切换类型（morph/fade）

### 6.2 COM 回读

用 `ppt-effect-studio/scripts/pptx_com_check.py`（需 pywin32）：

- 每页 `TimeLine.MainSequence.Count > 0`（图片版为 0 属正常）。
- `SlideShowTransition.EntryEffect`：
  - `3849` = fade
  - `3854` = push
  - `3895` = reveal
  - `3954` = morph
  - 其余（gallery / warp / doors / pageCurl / pan / prism）见 `10-transition-grammar.md` 第 1 节，不要凭记忆写。
- 抽 3 页看效果名/延迟。

### 6.3 视觉回读

- 导出 PNG，1600×900 全分辨率逐页看。
- 联系表只筛，不结论。
- `deck_intake.py` 的波次统计出现 `550` 是封面副标题的既定延迟，不是第三波没对齐；只有正文页出现 `550` 才检查。
- 动画的「节奏」最终要靠人看：如果第一眼不知道看哪，重排，不是加动画。

---

## 7. 页面级配方

| 页型 | 节奏 | 波次 |
|---|---|---|
| 封面 | `waves` 或 `cascade` | 背景 0 → 标题 300 → 副标题 550 |
| 目录 | `waves` | 标题 300 → 条目 350+i*220（≤6） |
| 章节幕 | `cascade` 或 `morph` | 大字 100 → 细线 300 → 辅助 600 |
| 架构页 | `waves` | 背景 0 → 分层 300 → 节点/连线 600 |
| 模块页 | `waves` | 标题 300 → 3–4 卡同波 600 |
| 数据页 | `waves` | 标题 300 → KPI 600 → 注释 900（复杂页可 400/800） |
| 对比页 | `waves` | 左 300 → 右 300 → 判断 600 |
| 时间轴 | `waves` | 线 0 → 节点 300 → 说明 600 |
| 收尾 | `waves` 或 `cascade` | 大字 300 → 链接/信息 600 |

---

## 8. 图片版 deck 的特殊情况

如果整套是「每页一张图」：

- `MainSequence.Count` 为 0 是正常的，不要当成动效缺失。
- 只能注页面切换（fade/morph），不能逐元素入场。
- 交付时必须明说「图片版，无逐元素动画」。
- 不要拿图片版冒充「可编辑 + 动效版」。

---

## 9. 常见失败

| 失败 | 原因 | 修法 |
|---|---|---|
| 动画很花，读者不知道看哪 | 没有叙事顺序 | 换 `waves`，按「先看什么」重排 |
| 20 个元素排到 1.5s 以后 | 用了 `base + i*70ms` | 改三波，并列同波 |
| Morph 不生效 | 没有同名 `!!` 对象 | 加同名对象，或改 fade |
| 每页都 Morph | 为了动而动 | 只留 3–5 个连续页 |
| COM 报溢出但看着没事 | `BoundHeight` 行高误差 / `!!` 装饰 | 排除 `!!`，差值 >5pt 再看全分辨率 |
| 图片版没有动画 | 整页是一张图 | 明说，或改可编辑版 |
