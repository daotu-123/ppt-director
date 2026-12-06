# 07 · 交付

> 交付不是「文件给你了」，是「你打开就能用，且知道限制」。

---

## 1. 交付物类型

| 类型 | 什么时候用 | 必须给 | 不能声称 |
|---|---|---|---|
| **editable-pptx** | 用户要改字/改图/答辩/汇报 | `.pptx` + PDF 预览 + 字体说明 + 讲稿（可选） | 「每页都能改」如果实际是图片 |
| **html-deck** | 网页演示/演讲者模式 | HTML 文件夹 + 启动说明 + 截图 | 「双击就能开」如果依赖本地服务 |
| **single-file-html** | 分享/单文件/杂志风 | 一个 `.html`（资源 base64 内嵌） | 「可编辑 PPTX」 |
| **image-deck** | 视觉统一/不用改字 | `.pptx` + `origin_image/` + 说明 | 「可逐字编辑」 |
| **pdf** | 打印/预览/发送 | `.pdf` + 页数/尺寸 | 「可编辑」 |
| **video** | 自播放/宣传 | `.mp4` + 封面 + 时长/分辨率 | 「PPT 文件」 |

---

## 2. 命名

```
<项目名>-<用途>-v<主版本>.<扩展名>
```

例：

- `示例产品-介绍-v6.pptx`
- `示例产品-介绍-v6.pdf`
- `示例产品-技术分享-v1.html`
- `示例产品-封面-v3.png`

不要：

- `final.pptx`
- `final-final.pptx`
- `新建文件夹 (2)`
- `幻灯片1.pptx`
- `未命名-1.pptx`

---

## 3. 目录结构

### 3.1 可编辑 PPTX

```
$DECK_DIR/示例产品-介绍-v6
  示例产品-介绍-v6.pptx
  示例产品-介绍-v6.pdf
  assets\
    images\
    fonts\            # 仅当需要随附字体（注意许可）
  notes\
    讲稿.md
  qa-report.md
  fact-ledger.md
  storyboard.md
```

### 3.2 HTML deck

```
...\示例产品-技术分享-v1\
  index.html
  assets\
    css\
    js\
    img\
  screenshots\
    01-cover.png
  README.md          # 启动方式、端口、已知限制
```

### 3.3 单文件 HTML

```
...\示例产品-分享-v1\
  示例产品-分享-v1.html
  screenshots\
    01-cover.png
  README.md
```

### 3.4 图片版

```
...\示例产品-图片版-v1\
  示例产品-图片版-v1.pptx
  origin_image\
    slide_01.png
    ...
  qa-report.md
```

---

## 4. 交付前验证

### 4.1 PPTX

```bash
# 页数 / 文本形状 / 图片数
python - <<'PY'
from pptx import Presentation
p = Presentation('deck.pptx')
print('slides:', len(p.slides))
for i, s in enumerate(p.slides, 1):
    texts = sum(1 for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip())
    pics = sum(1 for sh in s.shapes if sh.shape_type == 13)
    print(i, 'text:', texts, 'pic:', pics)
PY
```

- [ ] 能打开
- [ ] 页数对
- [ ] 文本形状 >0（可编辑版）
- [ ] 没有 `~$` 锁文件
- [ ] 文件大小合理（不是 0KB / 不是异常巨大）

### 4.2 HTML

```bash
# 本地起服务（不要用 file:// 测导出）
cd "$DECK_DIR/示例产品-技术分享-v1"
python -m http.server 8080
```

- [ ] 打开 `http://127.0.0.1:8080/`
- [ ] 键盘翻页
- [ ] 演讲者模式（如果承诺）
- [ ] 图片/字体加载
- [ ] console 无 error
- [ ] 1600×900 / 1920×1080 截图无裁切

### 4.3 单文件 HTML

- [ ] 双击打开（`file://`）
- [ ] 图片/字体不裂（base64 或相对路径同目录）
- [ ] 没有 CORS/跨域请求
- [ ] 换目录后仍能开

### 4.4 PDF

- [ ] 页数对
- [ ] 16:9（或用户指定比例）
- [ ] 字体已嵌入/可回退
- [ ] 链接可点
- [ ] 没有半页空白/黑边

### 4.5 图片版

- [ ] 每页 16:9，尺寸一致
- [ ] 图片清晰（1600×900 或更高）
- [ ] `.pptx` 页数 = 图片数
- [ ] 交付说明写明「图片版」

---

## 5. 交付说明模板

```markdown
# 交付说明

- 文件：示例产品-介绍-v6.pptx
- 页数：13
- 格式：可编辑 PPTX（文本/形状可改；照片为图片）
- 比例：16:9
- 字体：思源黑体 / 霞鹜文楷（如未安装，回退到系统字体）
- 动画：waves（0/300/600ms），第 2–5 页 Morph
- 已知限制：
  - 移动端仍是 WebView 壳，未做原生重构。
  - P10 的数字口径为「收集 582 / 通过 581」，页面只写收集。
- 源文件：
  - storyboard.md
  - fact-ledger.md
  - qa-report.md
```

### 不要写

- 「完美」「绝对没问题」
- 「已验证」但没实际打开
- 「可编辑」但实际是图片
- 「高清」但只有 1280×720

---

## 6. 路径规则

- 默认产物：`$DECK_DIR<deck-name>\`
- 数据/母版：`$PPT_EFFECT_HOME`
- **不写 C 盘**；必须写用户家目录/系统路径时先问。
- 不把临时文件（`.tmp`、`~$`、`cache`）打进交付目录。
- 不把源文件散落在桌面/下载目录。

---

## 7. 交付后的动作

- 如果用户说「可存」→ 把正式 `.pptx` / HTML 存进对应库；更新 `library/index.json`（如果走效果库）。
- 如果用户说「改」→ 先改 storyboard/fact ledger，再重做受影响页；不要直接改成品导致内容源不一致。
- 如果用户说「下次还用这个风格」→ 把视觉系统 ID、动效节奏、页型记进 `references/案例库.md`（Phase 3）。
- 如果发现引擎 bug/路径失效 → 记录到 `qa-report.md` 的「已知限制」，并修对应 skill 的 references。

---

## 8. 最终检查清单

- [ ] 交付物存在，路径正确
- [ ] 能打开，页数对
- [ ] 10 项硬门全 PASS
- [ ] 交付说明写清格式/限制
- [ ] 没有 C 盘写入
- [ ] 没有临时文件/锁文件
- [ ] 用户知道怎么改、怎么跑、找谁
