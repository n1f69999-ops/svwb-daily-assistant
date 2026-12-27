<p align="center">
  <img src="assets/hero.png" width="354" alt="小凤坐在卡牌上，用毛笔勾选每日任务">
</p>

<h1 align="center">影之诗日常助手</h1>

<p align="center"><strong>今天的日常，勾完就收工。</strong></p>
<p align="center"><img src="assets/edition.svg" width="338" alt="v1.0.1 · Windows x64 · 简体和繁体中文"></p>

<h3 align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe">下载 Windows 完整安装包</a></h3>
<p align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest">发行说明</a>　·　<a href="CREDITS.md">引用与致谢</a>　·　<a href="https://github.com/n1f69999-ops/svwb-daily-assistant/issues">反馈问题</a></p>

## 第一次使用

1. 在 Windows 10 / 11 x64 上下载 **SVWB-Daily-Setup.exe**，预留约 4 GB 空间。在「选择目标位置」点击「浏览」即可换盘或输入路径。建议使用独立目录。无需手动解压、配置 Python 或准备独立显卡。
2. 打开桌面的「影之诗日常助手」。左侧「关于与声明」可查看风险提示、国际服协议和引用信息。助手启动后默认未连接。
3. 游戏和安卓模拟器需自行准备。确认所在区服允许相关操作后，在「设备管理」中选择实例，连接后先核对任务内容。旧测试环境与正式版的数据分开保存。

> [!CAUTION]
> **本软件免费，谨防冒充官方收费。** 本项目供个人学习 Python、计算机视觉和界面自动化。使用自动化工具可能导致账号被封禁，人机模式也有风险。[国际服使用协议](https://shadowverse-wb.com/cht/terms/)的禁止事项第 16 项涉及影响服务的外部工具的制作、使用和分发。请遵守所在区服的实际规则。

## 能做什么

| 功能 | 说明 |
| --- | --- |
| 每日任务 | 识别剩余目标，跳过已完成项，按任务选择试用卡组。自动刷新会消耗游戏内的换任务机会。 |
| 人机练习 | 单独设置连战局数。遇到重复动作或长时间无进展时会尝试重新识别。 |
| 进度和通知 | 对局后复核任务，确认完成后停止并发送 Windows 通知。系统勿扰设置可能隐藏横幅。 |
| 本地反馈 | 运行记录保存在本机，导出默认仅含文字。分享前请遮盖玩家名、账号和设备地址。 |

## 设备与更新

- 建议使用 16∶9 横屏。MuMu 已有本机测试记录，优先尝试 1280 × 720。雷电和蓝叠已做离线适配，仍待实机验证。
- 不直接控制 Steam 版或 iOS 设备。暂未提供 macOS 和 Linux 客户端。
- 后续可以在助手中检查更新，程序会沿用原安装位置。**首次安装只下载 Setup**。Update 是增量包，update.json 是供助手核对更新的签名清单。
- 当前没有 Windows 发布者代码签名。请从本仓库发行页下载，并核对 SHA-256。更新清单签名不能代替 Windows 发布者签名。

<details>
<summary>查看「关于与声明」窗口</summary>

<p align="center"><img src="assets/about.png" width="540" alt="关于与声明窗口"></p>

</details>

## 仓库内容

完整运行程序见[发行页](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest)。仓库提供界面源码、[打包说明](packaging/README.md)与引用资料。GitHub 自动生成的 Source code 压缩包不包含完整程序。若仅预览声明窗口，可在安装 PySide6-Essentials 6.12.1 的 Python 3.12 环境下运行 `python daily-app/preview_about.py`。

## Contributors · 贡献者

| 参与者 | 工作 |
| --- | --- |
| [n1f69999-ops](https://github.com/n1f69999-ops) | 项目作者与维护者，负责产品设计、对局实测和发行 |
| [OpenAI Codex](https://openai.com/codex/) | AI 编程助手，协助开发、调试、测试和文档编写 |

## 引用与权利反馈

感谢 SWB-RL、SWB-project、MaaFramework、MaaSVWB、wb-reader 等项目。详见[上游版本、使用范围和素材来源](CREDITS.md)。本项目为非官方工具。游戏角色、美术、商标等归各自权利人所有。© Cygames, Inc.

**如有侵权，请联系删除。** 请通过 [Issues](https://github.com/n1f69999-ops/svwb-daily-assistant/issues/new) 提供涉及的文件、版本、权利来源和处理诉求。我们会尽快核实，必要时下架、删除或更正。请勿公开提交身份证件或登录凭据。
