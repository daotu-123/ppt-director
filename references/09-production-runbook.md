# 09 · V11 生产 runbook（以一个 13 页产品 deck 为样）

> 这是一次**真实跑通**的记录，不是流程图。样例 deck：`$DECK_DIR/example-deck`。
> 代码块默认是 bash；其中 `powershell.exe` 行是在 bash 里调用 PowerShell，所以用 `$VAR`。如果你直接在 PowerShell 里跑，改成 `$env:VAR`。
> `build_deck.py` 与 `apply_transitions.py` 是试点 deck 的项目脚本，不随本 skill 分发；前者按你的版式写，后者见 `references/10-transition-grammar.md` 第 4 节的最小实现说明。
> 适用：V11 纸感编辑，或任何「没有现成母版、需要用 python-pptx 精确排 13 页」的产品宣传 deck。
> 不适用：已有品牌模板、图片版 deck、纯 HTML 演示。

---

## 0. 路由结论

| 环节 | 用什么 | 路径 |
|---|---|---|
| 内容与事实 | 本 skill 的 G0/G1 | `templates/brief.md`、`templates/fact-ledger.md`、`templates/storyboard.md` |
| 版式生成 | 专用 python-pptx 生成器 | `$DECK_DIR/example-deck/build_deck.py` |
| 入场动效 | `ppt-effect-studio` 的注入器 | `$PPT_EFFECT_HOME/templates/inject_motion.py` |
| 页面切换 | `ppt-master` 的 transition API | `$PPT_MASTER_HOME/skills/ppt-master/scripts/pptx_transitions.py` |
| 结构体检 | `ppt-effect-studio` | `$PPT_EFFECT_HOME/scripts/deck_intake.py` |
| 规则验收 | 本 skill | `$PPT_DIRECTOR_HOME/scripts/deck_lint.py` |
| 渲染 / COM | PowerPoint + PowerShell | 见第 5 节 |

V11 不是独立引擎；它是「一套视觉规则 + 一份可复跑的生成器」。新 deck 不要复制这 13 页的内容，复制的是**流程与页型函数**。

---

## 1. G0：先把问题问全

`brief.md` 至少要写清：

- 受众：技术决策者 / 产品负责人 / 企业 AI 落地团队
- 场合：产品介绍，发布会后的深度讲解
- 交付：可编辑 PPTX（不是图片版）
- 页数：13
- 语言：中文
- 禁忌：不伪造 logo、产品截图、benchmark；不写「感谢聆听」

缺项只问一次，问全。不要边做边猜。

---

## 2. G1：事实台账与分镜

- 事实源：每个 F-id 记录原文 URL、口径、访问时间；外部事实与内部测量分表。
- 台账：`fact-ledger.md`，示例为 F01–F32；每条有原文、口径、检查时间。
- 分镜：`storyboard.md`，13 页；每页一个 claim，标题能独立成句。
- 已记录的冲突：页面可见日期与文档 meta 日期不一致时，以页面可见日期为准，并在台账注明。
- benchmark 一律标「官方口径，未独立复现」；换算、名义值、四舍五入都写明。

**先有台账，再写页面。** 页面上的每个数字都要能回指 F-id。

---

## 3. G2：两页样张

```bash
cd "$DECK_DIR/example-deck"
$PPT_MASTER_HOME/.venv/Scripts/python.exe build_deck.py --sample
```

产出 `示例产品-宣传-样张.pptx`，再导出 1600×900：

```bash
cp "示例产品-宣传-样张.pptx" sample-src.pptx
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$PPT_DIRECTOR_HOME/scripts/export_slides.ps1" -Src "sample-src.pptx" -OutDir "render" -Prefix "sample"
```

样张只做两页：封面 + 一句主张。用户确认视觉方向后再批量。不要先做 13 页再问。

这一轮的实际选择：V11 纸感编辑，暖纸 `#F2EDE2` + 墨 `#141519` + 单紫 `#6C4DFF`；理由是内容以规格、对照、案例为主，E01 的墨蓝电影感会偏「发布会」，V11 更像编辑部特稿。

---

## 4. 全量生产

### 4.1 生成静态 deck

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe build_deck.py --full
```

产出 `示例产品-宣传.pptx`（此时还是静态）。先复制一份静态备份：

```bash
cp "示例产品-宣传.pptx" "示例产品-宣传-静态.pptx"
```

### 4.2 注入入场动效

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_EFFECT_HOME/templates/inject_motion.py \
  --src "示例产品-宣传-静态.pptx" \
  --dst "示例产品-宣传.pptx" \
  --rhythm waves --transition fade --transition-duration 0.5 --max-effects 25
```

结果：314 条入场动画，单页最多 25；封面 0/300/550ms，正文 0/300/600ms。

> 注入器只认 `entrance_*` 家族；效果 md 里的 `entrance_float`、`entrance_glide` 是描述名，不要直接传。

### 4.3 写入切换语法

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe apply_transitions.py \
  --src "示例产品-宣传.pptx" --in-place
```

结果：`fade 5 / push 3 / reveal 5`；入场动画仍为 314。

规则与十套效果的完整 XML 见 `$PPT_DIRECTOR_HOME/references/10-transition-grammar.md`。**不要在这里手写 XML。**

---

## 5. 渲染与回读

### 5.1 全分辨率 PNG

PowerShell 5.1 打开中文路径会失败。先复制成 ASCII 名：

```bash
cp "示例产品-宣传.pptx" promo-src.pptx
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$PPT_DIRECTOR_HOME/scripts/export_slides.ps1" -Src "promo-src.pptx" -OutDir "render" -Prefix "slide"
```

`export_slides.ps1` 用 `Slide.Export(file, 'PNG', 1600, 900)`，输出 `render\slide-01.png` … `slide-13.png`。

### 5.2 溢出扫描

```bash
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$PPT_DIRECTOR_HOME/scripts/check_overflow.ps1" -Src "promo-src.pptx"
```

这是**筛查**，不是判决：

- `BoundHeight` 对 62–90pt 中文标题会高估 3–6pt；
- `!!` 装饰对象不参与；
- 差值 ≤5pt 且全分辨率目检无碰撞 → 放行；
- 真正压字 → 加框高，不缩字号。

这一轮剩 23 条高估，全部逐页看过，无实际碰撞。

### 5.3 结构与动画

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_EFFECT_HOME/scripts/deck_intake.py \
  "示例产品-宣传.pptx" --scan-placeholders
```

看：页数、尺寸、shape 数、图片数、占位词、越界、动画总数/单页峰值、切换分布。

### 5.4 COM 逐页回读

把 deck 复制成 ASCII 名，用 `$PPT_DIRECTOR_HOME/scripts/read_transitions.ps1 -Src "transition-test.pptx"` 读 `EntryEffect`、`Duration`、`MainSequence.Count`。已验证：

| 页 | 切换 | EntryEffect | 时长 | 动画 |
|---:|---|---:|---:|---:|
| 1 | fade | 3849 | 0.50 | 25 |
| 2 | reveal | 3895 | 0.90 | 22 |
| 3 | push | 3854 | 0.75 | 25 |
| 4 | fade | 3849 | 0.50 | 25 |
| 5 | reveal | 3895 | 0.90 | 25 |
| 6 | push | 3854 | 0.75 | 23 |
| 7 | fade | 3849 | 0.50 | 22 |
| 8 | reveal | 3895 | 0.90 | 23 |
| 9 | fade | 3849 | 0.50 | 25 |
| 10 | reveal | 3895 | 0.90 | 25 |
| 11 | push | 3854 | 0.75 | 25 |
| 12 | fade | 3849 | 0.50 | 25 |
| 13 | reveal | 3895 | 0.90 | 24 |

合计 314，和注入前一致。

---

## 6. 规则验收

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_DIRECTOR_HOME/scripts/deck_lint.py deck.json \
  --facts fact-ledger.md --storyboard storyboard.md
```

这一轮：PASS，0 errors，0 warnings，13 页，32 facts，32 referenced。

`deck_lint.py` 的 layout 数可能和 `deck_intake.py` 不同（13 vs 11）：前者数 `deck.json` 的 `layout` 字段，后者数 PPTX 实际 layout。不是失败，交付说明里写清用哪个口径。

---

## 7. 交付

必须齐：

- `示例产品-宣传.pptx`：动效 + 切换版
- `示例产品-宣传-静态.pptx`：无动画，编辑/打印用
- `示例产品-宣传-fade-only.pptx`：切换替换前的备份
- `render\slide-01..13.png` + `contact-sheet-13.png`
- `brief.md`、`fact-ledger.md`、`storyboard.md`、`deck.json`
- `qa-report.md`、`intake.json`、`README.md`

交付话术只写已验证的：页数、动画数、切换分布、已知限制。不要写「完美」「必过」。

---

## 8. 这次踩过的坑

| 坑 | 现象 | 修法 |
|---|---|---|
| 中文路径 + COM | `FileNotFoundException` / `0x8007007B` | 复制成 ASCII 文件名；PS 脚本也存 ASCII |
| `rule()` 参数顺序 | p04 构造时 `TypeError` | 统一 `rule(slide,x,y,w,color,h)` |
| 标题框太矮 | p08/p10/p11/p12 第二行压内容 | 两行 38–40pt 给 1.58 in，内容整体下移 |
| 收尾行距 | p13 两行 62pt 粘在一起 | 拆成 y1.52 h1.10 / y2.62 h1.10 |
| 7.5pt 标签 | 投影不可读 | 提到 8.5pt，删字不缩字号 |
| 页脚拆框 | 显示 `/ 13 01` | 单框右对齐 `NN  /  13` |
| 联系表误判 | 缩略图看着重叠 | 回 1600×900 全分辨率 |
| `BoundHeight` 误报 | COM 报溢出但目检没事 | 排除 `!!`，差值 ≤5pt 放行 |
| 切换 XML 顺序 | PowerPoint 报修复 | `p:transition` 必须在 `p:clrMapOvr` 后、`p:timing` 前 |
| 旧版兼容 | WPS/旧 PPT 不认 p14/p15/p159 | 用 `mc:AlternateContent` + fade fallback |
| Morph 无效 | 没有 `!!` 同名对象 | 不要硬上；V11 改用 fade/push/reveal |
| 全量重建覆盖 | `--full` 直接覆盖主文件 | 先复制静态备份，再注入 |

---

## 9. 复跑清单

```bash
cd "$DECK_DIR/example-deck"

# 1. 生成
$PPT_MASTER_HOME/.venv/Scripts/python.exe build_deck.py --full

# 2. 静态备份
cp "示例产品-宣传.pptx" "示例产品-宣传-静态.pptx"

# 3. 入场
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_EFFECT_HOME/templates/inject_motion.py \
  --src "示例产品-宣传-静态.pptx" --dst "示例产品-宣传.pptx" \
  --rhythm waves --transition fade --transition-duration 0.5 --max-effects 25

# 4. 切换
$PPT_MASTER_HOME/.venv/Scripts/python.exe apply_transitions.py \
  --src "示例产品-宣传.pptx" --in-place

# 5. 体检
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_EFFECT_HOME/scripts/deck_intake.py \
  "示例产品-宣传.pptx" --scan-placeholders

$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_DIRECTOR_HOME/scripts/deck_lint.py deck.json \
  --facts fact-ledger.md --storyboard storyboard.md
```

最后：实际放映一遍。机器检查只能证明结构没坏，证明不了切换好不好看。
