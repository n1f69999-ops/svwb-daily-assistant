<p align="center">
  <img src="assets/hero.png" width="392" alt="小凤坐在卡牌上，用毛笔勾选任务">
</p>

<h1 align="center">影之诗日常助手</h1>

<p align="center"><strong>今天的日常，勾完就收工。</strong></p>
<p align="center"><img src="assets/edition.svg" width="338" alt="1.0 Beta 2 · Windows x64 · 简体和繁体中文"></p>
<p align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/tag/v1.0.0-beta.2">查看测试版</a>　·　<a href="CREDITS.md">引用与致谢</a>　·　<a href="https://github.com/n1f69999-ops/svwb-daily-assistant/issues">反馈问题</a></p>

**本次公开的是 1.0 Beta 2 界面增量更新。** 适用于已安装 Windows x64 完整版 1.0.0-beta.1 的测试用户。**不支持首次安装**，没有旧版可以查看下方截图或单独预览声明窗口。完整运行环境、对战模型和游戏卡图不随此次更新发布。

> [!CAUTION]
> **免责声明**
>
> **本软件免费。** 如果你为本软件付了费，请向收费方申请退款。
>
> **本软件供个人学习 Python 编程、计算机视觉和 UI 自动化。** 我们倡导非商业使用，请勿冒充官方收费。
>
> **使用本软件可能导致游戏账号被封禁。** 人机模式也有风险。请先阅读[国际服使用协议](https://shadowverse-wb.com/cht/terms/)与所在区服的实际规则。

## 关于与声明

从助手左侧打开「关于与声明」，可以查看账号风险、官方协议、项目引用和问题反馈入口。打开窗口不会连接设备或开始任务。仅在你点击链接时才打开浏览器。

<p align="center"><img src="assets/about.png" width="540" alt="关于与声明窗口。包含免费说明、学习用途、账号风险、游戏协议和引用入口。"></p>

## 已安装 Beta 1 的测试用户

1. 在任务结束后退出助手。前往[发行页](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/tag/v1.0.0-beta.2)核对文件摘要，运行 **SVWB-Daily-Update.exe**，或通过安装版的「检查更新」获取。
2. 更新程序核对旧版本、通道、运行库标识及界面文件。缺少旧版、文件被改动或重复安装时会停止。
3. 重新打开助手，确认标题包含 **1.0.0-beta.2**，在左侧查看新增入口。此补丁不更新对战策略、识别资源或任务记录。

## 在没有旧版的电脑上预览窗口

源码提供单独运行「关于与声明」的入口，不提供完整游戏执行环境。建议使用 Windows x64 和 Python 3.12。在源码根目录运行以下命令。

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install PySide6-Essentials==6.12.1
.\.venv\Scripts\python.exe preview_about.py
```

## 源码与构建

- `daily-app/daily_ui.py` 是本次替换的界面文件，使用宿主提供的版本信息和控制器。
- `baseline.iss` 记录适用旧版的文件摘要。`release.json` 提供新版本标识、更新通道和验签公钥。
- 采用 [Inno Setup](https://jrsoftware.org/isinfo.php) 6.7.3。运行 `ISCC.exe update.iss` 在 out 目录构建补丁。默认向导使用英语。构建中文向导时用 `/DChineseMessages=中文消息文件路径` 指定兼容语言文件。自行编译的文件不具有维护者的更新清单签名。
- 本仓库仅公开此次界面更新相关文件。请分别核对 [Fluent 卡片模板](Fluent-LICENSE.txt) 和 [Lucide 图标](daily-app/ui-assets/Lucide-LICENSE.txt) 的许可文本。第三方项目的许可不会自动扩展至其他代码、模型和素材。

## 权利反馈与移除

本项目为非官方工具，未获游戏运营方认可或背书。游戏角色、卡图及界面美术归各自权利人所有。README 主图为基于此前生成的角色参考图重新绘制的 AI 插画，仅用于项目展示。© Cygames, Inc.

**如有侵权，请联系删除。** 请通过 [Issues](https://github.com/n1f69999-ops/svwb-daily-assistant/issues/new) 提供作品链接、受影响的文件或页面和权利说明。维护者会尽快核实，必要时下架、移除或更正。请勿公开提交身份证件、账号凭据和含有隐私的截图。详见[上游项目及素材引用](CREDITS.md)。
