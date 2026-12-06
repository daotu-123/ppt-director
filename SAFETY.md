# Safety

This repository is a skill: Markdown instructions plus a few local scripts. It does not run a service, install a driver, or open a network port. The risks come from the files you give it and from PowerPoint automation.

## 中文

### 脚本会做什么

| 脚本 | 行为 |
|---|---|
| `scripts/deck_lint.py` | 只读 `deck.json`、`fact-ledger.md`、`storyboard.md`；只使用 Python 标准库；不联网。 |
| `scripts/export_slides.ps1` | 通过 PowerPoint COM 打开一个 `.pptx`，只读、无窗口，逐页导出 PNG；会启动或复用 `POWERPNT.EXE`。 |
| `scripts/check_overflow.ps1` | 通过 PowerPoint COM 打开一个 `.pptx`，只读、无窗口，读取文本形状边界；会启动或复用 `POWERPNT.EXE`。 |
| `scripts/read_transitions.ps1` | 通过 PowerPoint COM 打开一个 `.pptx`，只读、无窗口，读取页面切换；会启动或复用 `POWERPNT.EXE`。 |
| `scripts/check_release.py` | 只读仓库文件，跑静态检查和模板 lint；不联网。 |
| `scripts/build_release.py` | 读仓库文件，写 `dist/` 下的 zip 与 sha256；不联网。 |

### 主要风险

- **不可信的 deck。** 文件可能包含宏、外部链接、嵌入对象或损坏结构。PowerPoint 是否执行宏、是否访问外部资源，取决于你的信任中心设置。只在你信任的文件上运行；先在副本上试，禁用宏，保留原始文件。
- **进程状态。** COM 脚本会启动或复用 `POWERPNT.EXE`，可能在你没有保存其他演示文稿时关掉它。运行前确认没有未保存的 PowerPoint 文档。
- **第三方内容。** 生成的 deck 可能含第三方商标、产品截图、数据或字体。开源仓库不附带这些内容；对外发布前自行清权。
- **没有沙箱。** 本 skill 不提供隔离环境，也不做安全审计。要在不可信环境里处理文件，请用一次性虚拟机或独立容器。
- **MIT 无担保。** 见 [LICENSE](LICENSE)。

### 报告安全问题

不要在公开 issue 里贴利用细节、客户文件或凭据。使用仓库 Security 页的 GitHub Security Advisories，或私下联系维护者。若仓库尚未配置 Security 页，先开一个不含细节的 issue，说明需要私下通道。

## English

### What the scripts do

- `deck_lint.py` reads JSON/Markdown only, uses the Python standard library, and does not touch the network.
- `export_slides.ps1`, `check_overflow.ps1`, and `read_transitions.ps1` use PowerPoint COM to open a `.pptx` read-only and without a window. They start or reuse `POWERPNT.EXE`.
- `check_release.py` reads repository files and runs static checks plus the template lint. It does not touch the network.
- `build_release.py` reads repository files and writes a zip and sha256 under `dist/`. It does not touch the network.

### Main risks

- **Untrusted decks.** A file may contain macros, external links, embedded objects, or malformed structures. Whether PowerPoint executes macros or follows external links depends on your Trust Center settings. Run these scripts only on files you trust; use a copy, disable macros, and keep the original.
- **Process state.** The COM scripts start or reuse `POWERPNT.EXE` and may close it while you have other unsaved presentations. Confirm there is no unsaved work before running them.
- **Third-party content.** A produced deck may contain third-party trademarks, product screenshots, data, or fonts. This repository does not distribute those assets; clear rights before publishing.
- **No sandbox.** This skill does not provide isolation or a security audit. Use a disposable VM or container for untrusted files.
- **MIT, no warranty.** See [LICENSE](LICENSE).

### Reporting a security issue

Do not post exploit details, client files, or credentials in a public issue. Use GitHub Security Advisories on the repository's Security tab, or contact the maintainer privately. If the Security tab is not enabled yet, open a minimal issue without details and ask for a private channel.
