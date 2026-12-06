# Changelog

## 0.2.3 — release packaging

- 新增双语入口：`README.en.md`，与 `README.md` 顶部互链；补 developer preview / breaking changes 提示。
- 新增 `SAFETY.md`：说明 COM 脚本会启动或复用 `POWERPNT.EXE`、只读打开但仍可能触发宏/外链、仅处理可信 deck；新增 `SECURITY.md` 说明私密漏洞报告流程。
- 新增 `THIRD_PARTY_NOTICES.md`：声明不打包任何第三方引擎源码，列出路由到的项目与各自许可证边界。
- 新增 `AGENTS.md`、`RELEASING.md`、`.editorconfig`、GitHub issue/PR 模板与 CI（Ubuntu/Windows × Python 3.10/3.12）。
- 新增 `scripts/check_release.py`：校验必需文件、版本一致性、双语互链、相对链接、绝对路径/个人标识/常见密钥、模板 lint。
- 新增 `scripts/build_release.py`：从 git 文件清单生成确定性 zip 与 sha256；默认要求工作树干净并通过发布检查。
- 无工作流行为变化；0.2.2 的 deck 流程、模板与 lint 结果保持不变。

## 0.2.2 — public preview

- 新增 `references/09-production-runbook.md`：V11 纸感编辑从 G0 到交付的真实跑通记录，含中文路径、COM 导出、切换 XML 顺序等坑。
- 新增 `references/10-transition-grammar.md`：十套效果母版的切换 XML、COM 常量、旧版 `mc:AlternateContent` 兼容写法与选型规则。
- V11 落成 `fade / push / reveal` 三语法；一个 13 页产品 deck 实测 314 条入场动画不变，切换分布 `fade 5 / push 3 / reveal 5`。
- 公开版整理：移除作者本机绝对路径、个人样张与效果预览图；路径改为环境变量；示例改为通用 10 页结构；补 README、LICENSE、CONTRIBUTING、`.gitignore`、`scripts/export_slides.ps1`、`scripts/check_overflow.ps1`、`scripts/read_transitions.ps1`。
- `templates/deck.json`、`templates/storyboard.md`、`templates/fact-ledger.md` 改为自洽的 10 页示例，`deck_lint.py` 可直接 PASS。

## 0.2.1

- 补 COM 导出/回读的 ASCII 路径规则与大字号 `BoundHeight` 误报判断。
- 补封面 550ms 回读说明。

## 0.2.0

- 吸收 16 个 PPT 相关 skill 的差异。
- 新增 V11 纸感编辑视觉系统与 `references/08-paper-editorial.md`。
- 补「借鉴规则」：只借判断标准，不借 Web 代码。
- `deck_lint.py` 接受 `V01–V99`。
- 用一个 13 页产品 deck 完成首个真实试点（PASS / 0 errors / 0 warnings）。

## 0.1.1

- 补 `metadata.role: director`。
- 收窄触发词，避免抢引擎的活。
- 补新增引擎路由、同名文件与跨引擎动效参数坑。

## 0.1.0

- 骨架：4 个 Gate、10 套视觉卡、引擎路由、10 项硬门、`deck_lint.py`。
