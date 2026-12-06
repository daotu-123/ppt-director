# 04 · 引擎路由

> 选错引擎 = 交付物错了。内容再好也白做。

---

## 1. 四个问题定路由

按顺序问：

1. **用户要改字吗？**
   - 要 → 可编辑 PPTX（`ppt-master`）或 HTML+PPTX（`huashu`/`dashi`）
   - 不要 → 图片版（`codex-ppt`）或 PDF
2. **是网页演示/演讲者模式吗？**
   - 是 → `html-ppt` / `guizang` / `dashi`
   - 否 → 继续
3. **是单文件分享/杂志风/瑞士风/发布会吗？**
   - 是 → `guizang`
   - 否 → 继续
4. **是品牌级、要方向探索吗？**
   - 是 → `huashu-design` 三方向
   - 否 → `ppt-master` 默认

---

## 2. 路由表

| 信号 | 引擎 | 入口 | 产出 | 不要用它做 |
|---|---|---|---|---|
| PPT/PPTX/答辩/汇报/要能改 | `ppt-master` Generate | `$PPT_MASTER_HOME/skills/ppt-master` | 可编辑 `.pptx` | 网页演示、单文件分享 |
| 已有 PPTX，只改内容/加页/加动画 | `ppt-master` Edit Native | 同上 | 保留原设计的新 `.pptx` | 重做视觉（走 Generate） |
| 只有图片，要还原成可编辑页 | `ppt-master` Image to PPTX | 同上 | 分层可编辑 `.pptx` | 纯图片版（走 codex-ppt） |
| 已有 PPTX，保留文案/页序，只美化 | `ppt-master` Beautify | 同上 | 美化后的 `.pptx` | 改内容结构 |
| 网页演示/演讲者模式/36 主题 | `html-ppt` | `$HTML_PPT_HOME` | HTML deck | 必须可编辑 PPTX |
| 单文件/杂志风/瑞士风/观众屏 | `guizang-ppt-skill` | `$GUIZANG_HOME` | 单文件 HTML | 大段表格、多人协作 |
| 快速多方案/浏览器改稿 | `dashi-ppt` | `$DASHI_HOME/skills/dashi-ppt` | HTML + PPTX/PDF | 最高审美/复杂动画 |
| 品牌级/方向探索/不像 AI | `huashu-design` | `$HUASHU_HOME` | HTML → PDF/PPTX | 每套内部汇报都走 |
| 整页图片/视觉统一/不用改字 | `codex-ppt` | `$CODEX_PPT_HOME/skills/codex-ppt` | 图片版 `.pptx` | 需要逐字编辑 |
| 用效果 N/注动效/复审效果库 | `ppt-effect-studio` | `$PPT_EFFECT_HOME` | 效果复用/动效版 | 内容叙事、引擎路由 |
| 论文/组会/文献汇报/答辩 | `nature-paper2ppt` | `$NATURE_PAPER2PPT_HOME` | 可编辑 `.pptx` + `qa_report.md` | 普通主题 deck（走 ppt-master） |
| 截图/扫描 PDF/图片型 PPTX 还原 | `nature-image2ppt` | `$NATURE_IMAGE2PPT_HOME` | 对象级可编辑 `.pptx` + QA JSON | 从零写内容（走 ppt-master） |
| 脚本批量建/读/改/模板/渲染 | `powerpoint` | `$POWERPOINT_HOME` | `.pptx` / JSON outline / PNG | 完整视觉设计（走 ppt-master） |
| 信息图/高密度信息大图 | `baoyu-infographic` | `$BAOYU_INFOGRAPHIC_HOME` | `infographic/<slug>/infographic.png` | 多页 deck |
| 架构/流程/时序/ER/54 类图 | `diagram-design` | `$DIAGRAM_DESIGN_HOME` | 自包含 HTML + SVG/PNG/PDF | 整套 deck |

---

## 3. `ppt-master`：可编辑 PPTX 的主力

### 3.1 强制加载顺序

不要直接跑脚本。按它自己的规矩：

1. `skill_view(name='ppt-master')` 读 SKILL.md。
2. 跑完整性门：
   ```bash
   python "$PPT_MASTER_HOME/skills/ppt-master/scripts/attribution_guard.py"
   ```
   非 0 就停，不要修、不要绕。
3. 读 `$PPT_MASTER_HOME/skills/ppt-master/workflows/routing.md`。
4. 只选 **一个** 顶层路由：
   - Generate PPTX（新建/重建/美化）
   - Create Template（做可复用模板）
   - Edit Native PPTX（保留原设计改）
5. 只读该路由的 runtime authority；不要跨路由加载。

### 3.2 选哪个子路由

| 情况 | 子路由 |
|---|---|
| 普通新建，要完整设计 spec | `workflows/generate-pptx.md` |
| 明确要快、跳过 spec | `workflows/profiles/quick-generate.md` |
| 图片是页面帧，要还原 | `workflows/profiles/image-to-pptx.md`（永远 Quick） |
| 已有 PPTX，保留文案/页序，只美化 | `workflows/profiles/beautify-pptx.md` |
| 已有 PPTX，保留原生设计，改内容/加页/加动画 | `workflows/edit-native-pptx.md` |
| 做品牌/风格/版式/deck 模板 | `workflows/create-template.md` |

**硬规则**：Image to PPTX 和 Beautify 互斥；不要同时加载两个 runtime。普通 Generate 和 Quick 也不要混。

### 3.3 交接

把 `storyboard.md` 当唯一内容源，按它的页序/claim/证据喂给 `ppt-master`。不要在生产过程中另写一套文案。若 `ppt-master` 的 gate 要求改结构，先在 storyboard 里改，再回生产。

### 3.4 常见坑

- `python3` 在 Windows 可能是 WindowsApps stub（exit 9009，无输出）→ 用 `python`。
- 不要 `cd` 到 skill 目录；用环境变量拼绝对路径。
- 不要在 Generate 里偷偷用 Edit Native 的 post-processing；按所选 route 的步骤走。
- 不要为了「快」跳过 attribution guard；它是完整性门。

---

## 4. `ppt-effect-studio`：效果库与动效

### 4.1 什么时候用

- 用户明确说「用效果 3 / 参考这套 / 复刻这个效果」。
- 需要给已有 PPTX 注入 `waves` / `cascade` / `morph`。
- 需要复审一批效果母版（库复审模式）。
- 需要 10 套视觉母版的 `.pptx` 作为起点。

### 4.2 命令

```bash
# 看效果步骤
python "$PPT_EFFECT_HOME/scripts/effect_lib.py" show 效果3

# 新建效果骨架
python "$PPT_EFFECT_HOME/scripts/effect_lib.py" new 效果11 --title "..."

# 注入动效（用 ppt-master 的 venv，含 python-pptx + lxml）
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/templates/inject_motion.py" \
  --src in.pptx --dst out.pptx --rhythm waves --max-effects 25

# 体检
"$PPT_MASTER_HOME/.venv/Scripts/python.exe" \
  "$PPT_EFFECT_HOME/scripts/deck_intake.py" out.pptx --scan-placeholders
```

### 4.3 规则

- 效果 1/10 是 45ms cascade / 24 波；效果 2–9 是 50–55ms / 13–18 波。交付前必须登记节奏，不能混。
- 效果 2–9 的 md 里可能有 `entrance_float` 这类描述名；`inject_motion.py` 只认 `entrance_fade` / `entrance_zoom` / `entrance_expand` / `entrance_wipe` / `entrance_fly` / `entrance_dissolve`。不要传描述名。
- Morph 藏在 `mc:AlternateContent` 的 `p159:morph`；不要只读 `<p:transition>`。
- 图片版 PPTX 做不了逐元素入场；只注页面切换。

### 4.4 V11 纸感编辑的生产

V11 不是独立引擎，但当前没有现成模板；它用一份可复跑的 python-pptx 生成器生产精确版式：

- 生成器：`$DECK_DIR/example-deck/build_deck.py`
- 结构：`$DECK_DIR/example-deck/deck.json`
- 规则：`$PPT_DIRECTOR_HOME/references/08-paper-editorial.md`
- 生产顺序：先生成静态 `.pptx` → 复制静态备份 → 用 `inject_motion.py --rhythm waves --max-effects 25 --transition fade --transition-duration 0.5` 注入入场 → 再用 `apply_transitions.py --in-place` 写入 `fade 0.5 / push 0.75 / reveal 0.9` 三语法。
- 切换规则：纸页续页 `fade`，纸页开新章节 `push`，黑页证据/收尾 `reveal`；不写 Morph（无跨页 `!!` 对象）。完整十套切换表见 `$PPT_DIRECTOR_HOME/references/10-transition-grammar.md`。
- 全流程与踩坑见 `$PPT_DIRECTOR_HOME/references/09-production-runbook.md`。
- 不要把 V11 的 `python-pptx` 生成器当作通用引擎；它只服务这套版式。新内容优先改 `deck.json` 与生成器里的页函数，不手改 XML。

---

## 5. `html-ppt`：网页演示

### 5.1 什么时候用

- 用户要「网页版 / 能点的 / 浏览器打开 / 演讲者模式」。
- 需要 36 主题、36 版式、27 CSS + 20 canvas 动效。
- 不需要可编辑 PPTX，或可以接受 HTML→PDF/PPTX 的转换。

### 5.2 入口

`$HTML_PPT_HOME`；先 `skill_view(name='html-ppt')`，按它的主题/版式索引选，不要随机抽。

### 5.3 交接

- 仍然用 `storyboard.md` 的页序与 claim。
- 选定主题后，整套统一；不要每页换主题。
- 演讲者模式要实际打开检查（S 键、计时、备注）。
- 交付时给本地 HTML + 启动方式；如果用户要链接，再部署。

### 5.4 坑

- HTML deck 不是 PPTX；用户说要改字时，不要用 HTML 糊弄。
- 1080p 下正文 <14px 会看不清；投影距离 10m 时更严重。
- 动效多不等于高级；一页一个主动作。

---

## 6. `guizang-ppt-skill`：单文件强风格

### 6.1 什么时候用

- 分享/演讲/发布会/杂志风/瑞士风。
- 要单文件 HTML、双击就能开、发链接就能看。
- 需要演讲者视图 + 观众屏同步。

### 6.2 两种风格

- **A 电子杂志**：衬线 + WebGL 流体 + 暖色；适合叙事/品牌。
- **B 瑞士国际主义**：无衬线 + 网格点阵 + IKB/柠檬黄/柠檬绿/安全橙；适合理性/设计/技术。

### 6.3 硬规则

- 瑞士风正文必须写 `data-layout`，使用 S01–S22 锁定版式。
- 跑校验器：
  ```bash
  node "$GUIZANG_HOME/validate-swiss-deck.mjs" <deck.html>
  node "$GUIZANG_HOME/validate-presenter-mode.mjs" <deck.html>
  ```
  （脚本名/路径以 skill 内为准；先 `skill_view`。）
- 不适合大段表格、培训课件、多人协作。

---

## 7. `dashi-ppt`：JSON 计划 + 3+1 方案

### 7.1 什么时候用

- 快速出多方案：每逻辑页 3 个模板 + 1 个定制。
- 想在浏览器里改稿、导出 PPTX/PDF。
- 内容结构清楚、视觉要求中上，不需要品牌级定制。

### 7.2 入口

`$DASHI_HOME/skills/dashi-ppt`。

流程：
1. 写 `page-content-pack.json`（每页一个 `PageContentPack`）。
2. `goal:scaffold` 生成 `goal.json`（3 template + 1 bespoke）。
3. 渲染脚本：
   ```powershell
   & "$DASHI_HOME/skills/dashi-ppt/scripts/render_goal_deck.ps1" `
     "output/<deck>/goal.json" "output/<deck>/ppt/index.html"
   ```
4. 跑 `validate:goal-spec` / `validate:swiss` / `validate:goal-copy`。
5. 预览服务导出 PPTX/PDF。

### 7.3 坑

- 不要手写自由 HTML slide；用它的 schema。
- 不要留默认文案（AI Capital / SoundWave / Key Metrics 等）。
- 媒体槽必须填真实路径；不能留空或伪造。
- 输出目录写在当前工作目录，不写进 skill 的 `project/output`。

---

## 8. `huashu-design`：品牌级方向

### 8.1 什么时候用

- 品牌级、要方向探索、要「不像 AI 做的」。
- 用户没有明确视觉参考，或明确说「给我几个方向」。
- 需要 HTML → PDF/PPTX 两条路线。

### 8.2 硬门

- 任何新视觉设计，先出 **3 个差异化方向真实初稿**；用户选定后才执行。
- 品牌/产品必须走资产协议：真实 logo、产品图、UI 截图；不许 CSS 剪影代替。
- 反 AI slop：紫渐变、emoji、圆角卡+左 border、SVG 假图、Inter 当 display 等。

### 8.3 交付链

- HTML deck → 自动 PDF（`scripts/export_deck_pdf.mjs`）。
- 要可编辑 PPTX：
  - HTML 还没写 → `scripts/html2pptx.js`（4 条硬约束）。
  - HTML 已写好/视觉驱动/继承甲方模板 → `scripts/pptx_from_rendered.py`（读渲染坐标，零改造）。
- ≥5 页先做 2 页 showcase 定 grammar，再批量。

### 8.4 不要用

- 普通内部汇报（流程太重）。
- 只要一份可编辑 PPTX、没有品牌需求。
- 纯动画长片（走它的动画线，不走 deck 线）。

---

## 9. `codex-ppt`：图片版 deck

### 9.1 什么时候用

- 用户接受「每页一张图」，不需要逐字编辑。
- 文章/报告/论文/笔记转视觉统一的 deck。
- 有明确审批门、可并行子代理。

### 9.2 硬规则

- 每页最终图必须由选定后端生成；不许 Pillow/SVG/HTML 截图冒充。
- 先审批 outline → style → backend → 1 张 sample，再批量。
- 样本批准后，剩余页必须分派给 slide subagent（有子代理时）。
- 主 agent 负责状态记录、QA、讲稿、组装；子代理不改 outline/spec/其他页。
- 最终 `.pptx` 由 `scripts/assemble_ppt.py` 组装。

### 9.3 不要用

- 用户要改字/改图表/改结构。
- 需要原生形状、母版、模板继承。
- 没有图片后端/子代理，却硬要做全套。

---

## 10. 交接契约

不管走哪个引擎，交接时都要给：

1. `brief.md`（受众/场合/交付物/页数）
2. `fact-ledger.md`（所有 F-id）
3. `storyboard.md`（页序/claim/证据/锚点/动效）
4. 品牌资产路径（logo/产品图/UI/色板/字体）
5. 视觉系统 ID（E01–E10、V11 或外部主题）
6. 交付格式与验收标准

生产过程中：

- 不另写文案；所有文案回 storyboard 改。
- 不擅自改页序；要改先改 storyboard。
- 不把「引擎默认主题」当最终视觉；先过 G2。
- 发现引擎做不到的承诺（如可编辑/动画），立刻回报，不要静默降级。

---

## 11. 常见误路由

| 误路由 | 后果 | 正确 |
|---|---|---|
| 用户说「PPT」就做 HTML | 不能改字，返工 | 默认 `ppt-master` 可编辑 PPTX |
| 用户要改字却走 `codex-ppt` | 每页是图，改不了 | 走 `ppt-master` |
| 用户要网页演示却走 `ppt-master` | 没有演讲者模式/交互 | 走 `html-ppt`/`guizang` |
| 已有 PPTX 却走 Generate | 原设计丢了 | 走 Edit Native |
| 只有图片却走 Generate | 无法还原分层 | 走 Image to PPTX |
| 内部汇报走 `huashu` 三方向 | 流程太重，过度设计 | 走 `ppt-master` + 2 套样张 |
| 品牌级走 `dashi` 默认主题 | 像模板，缺品牌 | 走 `huashu` 或定制视觉 |

---

## 12. 同名文件坑

同名不等于同体系。读之前先确认它属于哪个引擎；不要按文件名搜索后直接读。

| 同名 | 分布 | 差别 | 规则 |
|---|---|---|---|
| `animations.md` ×3 | `ppt-master`、`html-ppt`、`huashu-design` | 原生 PPTX 动画 / CSS+canvas FX / Remotion+GSAP | 各读各的；director 只读 `05-motion-grammar.md` |
| `layouts.md`、`themes.md`、`presenter-mode.md` ×2 | `html-ppt`、`guizang-ppt-skill` | 两套 HTML 模板体系，布局/主题模型不兼容 | 路由到哪个引擎，就读哪个引擎的 |
| `workflow.md` ×3、`manifest.yaml` ×2 | `huashu-design`、`nature-paper2ppt`、`nature-image2ppt` | 三套流水线，论文/图像还原不可互换 | 专业引擎自包含；director 不编辑、不跨读 |
| `template-swiss.html`、`validate-swiss-deck.mjs` ×2 | `guizang-ppt-skill`、`dashi-ppt` | dashi 内有 guizang 的瑞士模板/校验器副本 | guizang 是源、dashi 是 fork；不手工同步 |
| `reporting.md` ×2 | `better-typography`、`better-motion` | 领域不同，不是同一份报告规范 | 各读各的 |
| `gates.md` / `06-quality-gates.md` / `self-review.md` | `hallmark`、`ppt-director`、`nature-paper2ppt` | 网页 Floor / deck 级 10 门 / 论文引擎自审 | 验收层级不同；deck 级归 director，引擎级留在引擎 |

---

## 13. 跨引擎动效参数

不要把一个体系的毫秒数翻译成另一个体系的毫秒数；只传「节奏名」，数值归引擎。

| 体系 | 参数 |
|---|---|
| `ppt-director` | `waves` 0/300/600ms；`cascade` 45ms（E01/E10）或 50–55ms（E02–E09） |
| `ppt-master` | `--animation-stagger` 默认 0.5s；`--animation-duration` 默认 0.4s；CLI fade 0.4s，公开 Python builder 旧版 0.5s |
| `ppt-effect-studio` | 同波间隔 300–500ms；`60+i*80ms` 逐元素排队是廉价感来源 |
| `huashu-design` | 入场 `expoOut`、出场 `easeIn`、toggle `overshoot`；视频 25fps |
| `html-ppt` | CSS/canvas FX 自带时长，按主题与页面节奏选，不套 PPTX 参数 |

**规则**：director 只说「这套用 `waves` / `cascade` / `morph` / `none`」；具体延迟、时长、缓动由所选引擎或 `ppt-effect-studio` 决定。跨引擎换算会制造假精确。
