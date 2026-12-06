# 10 · 十套效果切换语法

> 这页回答两件事：**十套效果各自用什么页面切换**，以及**新 deck 该选哪一种**。
> 前提：十套效果不是十种动画皮肤，是十种**视觉系统 + 一个切换签名**。一套 deck 只认一个签名，不做十合一。
> 母版：`$PPT_EFFECT_HOME/library/effects/效果1..10/效果N.pptx`
> 描述：`$PPT_EFFECT_HOME/library/effects/效果N/效果N.md`

---

## 1. 实测总表

所有 `EntryEffect` 由 PowerPoint COM 在母版第 2 页回读；切换 XML 由解包 `slideN.xml` 提取。

| 效果 | 视觉系统 | 切换 | 时长 | COM `EntryEffect` | slide XML |
|---|---|---|---:|---:|---|
| 效果1 | 斜切视窗 / 墨蓝电影感 | Morph（byObject） | 0.85s | `3954` | `<p159:morph option="byObject"/>` |
| 效果2 | 瑞士红黑粗网格 | Push（右） | 0.75s | `3854` | `<p:push dir="r"/>` |
| 效果3 | 砖红人文画册 | Gallery（右） | 0.90s | `3881` | `<p14:gallery dir="r"/>` |
| 效果4 | 曜石黑金对称聚光 | Warp（界面显示 Zoom） | 0.80s | `3888` | `<p14:warp dir="in"/>` |
| 效果5 | 冷钢蓝双幕 | Doors（垂直） | 0.85s | `3884` | `<p14:doors dir="vert"/>` |
| 效果6 | 宣纸墨绿朱砂 | Page Curl（单页） | 0.85s | `3947` | `<p15:prstTrans prst="pageCurlSingle" invX="1"/>` |
| 效果7 | 雾霾蓝 Bento | Pan（右） | 0.75s | `3932` | `<p14:pan dir="r"/>` |
| 效果8 | 深海青宽银幕 | Reveal（右） | 0.90s | `3895` | `<p14:reveal dir="r"/>` |
| 效果9 | 深紫数据舱 | Prism（界面显示 Cube） | 0.85s | `3916` | `<p14:prism dir="r"/>` |
| 效果10 | 暖灰陶土建筑网格 | Morph（byObject） | 0.85s | `3954` | `<p159:morph option="byObject"/>` |

公共事实：

- 十套都是 10 页；**第 1 页 fade 0.5s**，第 2–10 页才是签名切换。
- 效果1/10 的 Morph 必须包在 `mc:AlternateContent` 里，`p159` 是 PowerPoint 2019/365 的命名空间；旧版 PowerPoint / WPS 走 `<mc:Fallback><p:transition><p:fade/></p:transition></mc:Fallback>`。
- `p14` = PowerPoint 2010+；`p15` = PowerPoint 2013+。写这些切换时，`<p:transition>` 必须放在 `p:clrMapOvr` 之后、`p:timing` 之前，否则 PowerPoint 会报修复。
- 这些是**母版签名**，不是生产时必须照搬；新 deck 选一个家族，统一用。

---

## 2. 为什么 V11 不用 Morph

V11 纸感编辑的页面没有跨页连续对象：每页的标题、色块、数字都是独立命名的，没有 `!!` 同名配对。Morph 找不到配对对象，会退化成 fade；强行加 `!!` 又会把版式绑死，改一页牵动十页。

所以 V11 不用 Morph，改用**三种切换组成一套语法**：

| 切换 | 时长 | 语义 | 用于 |
|---|---:|---|---|
| `fade` | 0.50s | 纸页翻过去，不打断阅读 | 封面、纸页续页 |
| `push` | 0.75s | 纸页被推开，进入新章节 | 纸页的第一个章节页 |
| `reveal` | 0.90s | 幕布揭开，黑页证据登场 | 黑底主张 / 数据 / 案例 / 收尾 |

这不是「十选三」的抽样，而是一条叙事规则：**纸页用 fade 保持连续，换章节用 push，进黑页用 reveal。** 黑页是证据，不是装饰，所以它值得一个更慢的揭幕。

---

## 3. 一个 13 页 deck 的实际映射

deck：`$DECK_DIR/example-deck/示例产品-宣传.pptx`
脚本：`$DECK_DIR/example-deck/apply_transitions.py`（试点 deck 的项目脚本，不随 skill 分发；通用写法见第 4 节）

| 页 | 页面 | 底色 | 切换 | 时长 | 理由 |
|---:|---|---|---|---:|---|
| 1 | 封面 | 黑 | fade | 0.50 | 最低干扰 |
| 2 | 定位 | 黑 | reveal | 0.90 | 主张揭幕 |
| 3 | 规格 | 纸 | push | 0.75 | 新章节 |
| 4 | 架构 | 纸 | fade | 0.50 | 续页 |
| 5 | 预训练 | 黑 | reveal | 0.90 | 证据 |
| 6 | 成本 | 纸 | push | 0.75 | 新章节 |
| 7 | Work360 | 纸 | fade | 0.50 | 续页 |
| 8 | 行业案例 | 黑 | reveal | 0.90 | 证据 |
| 9 | 制造 | 纸 | fade | 0.50 | 续页 |
| 10 | 长周期 | 黑 | reveal | 0.90 | 证据 |
| 11 | 科学 | 纸 | push | 0.75 | 新章节 |
| 12 | 安全 | 纸 | fade | 0.50 | 续页 |
| 13 | 收尾 | 黑 | reveal | 0.90 | 收束 |

统计：`fade 5 / reveal 5 / push 3`；314 条入场动画一条未动。

---

## 4. 怎么写入新 deck

不要手改 XML。用 `ppt-master` 的 `pptx_transitions.py`，它负责命名空间、`mc:AlternateContent`、`p:clrMapOvr` 顺序和回读。

下例的 `apply_transitions.py` 是试点 deck 的 30 行映射脚本，不随本 skill 分发；它只做三件事：校验页数、逐页调用 `apply_slide_motion`、读回 `canonical_effect` 并确认 `timing` 计数未变。你也可以直接在 `ppt-master` 里按 `PAGE_MAP` 逐页调用，不必复制这个脚本。

```bash
cd "$DECK_DIR/example-deck"
$PPT_MASTER_HOME/.venv/Scripts/python.exe apply_transitions.py \
  --src "示例产品-宣传.pptx" --in-place
```

`--in-place` 会先备份为 `示例产品-宣传-fade-only.pptx`，再逐页替换。脚本会：

1. 校验页数 = 映射条数；
2. 记录替换前后的 `timing` 计数；
3. 写入后读回 `canonical_effect`；
4. 计数变化或读回不一致就退出，不保存。

自定义映射：改 `PAGE_MAP`（1-based 页号 → `(effect, duration, reason)`），不要用循环硬套。

---

## 5. 校验

### 5.1 结构

```bash
$PPT_MASTER_HOME/.venv/Scripts/python.exe \
  $PPT_EFFECT_HOME/scripts/deck_intake.py \
  "示例产品-宣传.pptx" --scan-placeholders
```

看 `切换：{'fade': 5, 'reveal': 5, 'push': 3}`，以及动画数是否仍为 314、单页 ≤25。

### 5.2 COM 回读

PowerShell 5.1 + 中文路径会报 `FileNotFoundException` / `0x8007007B`。把 deck 复制成 ASCII 文件名再读。

```powershell
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open("$DECK_DIR/transition-test.pptx", $true, $false, $false)
1..13 | ForEach-Object {
  $s = $pres.Slides.Item($_)
  "{0} effect={1} duration={2} anim={3}" -f $_, `
    $s.SlideShowTransition.EntryEffect, `
    $s.SlideShowTransition.Duration, `
    $s.TimeLine.MainSequence.Count
}
$pres.Close(); $ppt.Quit()
```

已验证的常量：

| 切换 | `EntryEffect` |
|---|---:|
| fade | `3849` |
| push | `3854` |
| reveal | `3895` |
| morph | `3954` |

其余效果（gallery / warp / doors / pageCurl / pan / prism）的常量见第 1 节；不要凭记忆写。

### 5.3 视觉

切换不改变几何，静态 PNG 仍然有效；但**必须实际放映一遍**，确认：

- push 的方向不会让右栏内容先出画；
- reveal 在黑页上不会把标题切成两半；
- 连续 fade 不显得拖沓。

联系表只筛页，不验切换。

---

## 6. 选型规则

1. **先看视觉系统有没有跨页连续对象。** 有 3–5 页连续变形 → Morph；没有 → 不要 Morph。
2. **一套 deck 只用一个切换家族。** 可以像 V11 一样用 2–3 个同族切换表达语义，但不要这页 push、下页 cube、再下页 page curl。
3. **切换服务叙事，不服务炫技。** 新章节才 push；黑页证据才 reveal；其余 fade。
4. **时长 0.75–0.90s 是上限。** 超过 1s，读者开始等动画。
5. **旧版兼容**：`p14/p15/p159` 都要有 fade fallback；WPS 可能降级，交付前在目标机器上放一遍。

---

## 7. 十套效果的完整入口

- 视觉卡与选型矩阵：`$PPT_DIRECTOR_HOME/references/02-visual-systems.md`
- 动效节奏：`$PPT_DIRECTOR_HOME/references/05-motion-grammar.md`
- 效果库：`$PPT_EFFECT_HOME/library/index.json`
- 100 页总库：`$PPT_EFFECT_HOME/exports/v10_100`
- 整套生成器：`$PPT_EFFECT_HOME/exports/build_10x10_library.py`
