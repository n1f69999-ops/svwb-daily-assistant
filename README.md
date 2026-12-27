<p align="center">
  <img src="assets/hero.png" width="354" alt="小凤坐在卡牌上，用毛笔勾选每日任务">
</p>

<h1 align="center">影之诗日常助手</h1>

<p align="center"><img src="assets/edition.svg" width="338" alt="v1.0.1 · Windows x64 · 简体和繁体中文"></p>

<h3 align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe">下载 Windows 完整安装包</a></h3>
<p align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest">发行说明</a>　·　<a href="CREDITS.md">引用与致谢</a>　·　<a href="https://github.com/n1f69999-ops/svwb-daily-assistant/issues">反馈问题</a></p>

在安卓模拟器上打人机，清《Shadowverse: Worlds Beyond》的每日任务。助手会按任务选试用卡组，做完自动停止并通知你。

> [!CAUTION]
> **本软件免费，谨防冒充官方收费。** 本项目供个人学习 Python、计算机视觉和界面自动化。使用自动化工具可能导致账号被封禁，人机模式也有风险。[国际服使用协议](https://shadowverse-wb.com/cht/terms/)的禁止事项第 16 项涉及影响服务的外部工具的制作、使用和分发。请遵守所在区服的实际规则。

## 怎么用

1. 下载 `SVWB-Daily-Setup.exe`，双击安装。想装到 D 盘，点「浏览」选个空文件夹。需要 Windows 10 或 11（64 位），建议预留 4 GB。
2. 在安卓模拟器里打开游戏，停在首页。建议用 MuMu，分辨率设为 1280 × 720。雷电和蓝叠还没做过实机测试。
3. 打开助手，在「设备管理」里连接模拟器。核对任务后再开始。**自动刷新会用掉游戏里的换任务机会。**

只打人机的话，可以自己设连战局数。暂不支持 Steam 版和 iOS 版。

<details>
<summary>查看「关于与声明」窗口</summary>

<p align="center"><img src="assets/about.png" width="540" alt="关于与声明窗口"></p>

</details>

## 更新和换盘

- **原地更新**　在助手里点「检查更新」，程序会装回原目录。手动更新请下载 `SVWB-Daily-Update.exe`。
- **换盘**　[备份记录](packaging/README.md#换盘)后退出助手，卸载旧版，再用完整安装包选新目录。测试版和正式版各自保存记录。
- **校验文件**　Windows 安装包没有发布者签名。可在[发行页](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest)核对 SHA-256。助手用 `update.json` 验证更新清单的签名。

## 反馈问题

[提交问题](https://github.com/n1f69999-ops/svwb-daily-assistant/issues/new)时，请写清助手版本、模拟器和卡在哪一步。运行记录保存在本机，默认只导出文字。上传前请遮住玩家名、账号和设备地址。

## 源码

仓库里有[界面代码](daily-app/)、[启动器和安装脚本](packaging/)。GitHub 的 Source code 压缩包不能直接运行。只想看「关于与声明」窗口，可以按[预览脚本](daily-app/preview_about.py)开头的步骤操作。

## Contributors · 贡献者

| 参与者 | 分工 |
| --- | --- |
| [n1f69999-ops](https://github.com/n1f69999-ops) | 开发、实测和维护 |
| [OpenAI Codex](https://openai.com/codex/) | 协助写代码、测试和整理文档 |

感谢 SWB-RL、SWB-project、MaaFramework、MaaSVWB、wb-reader 等项目。详见[引用与许可](CREDITS.md)。

本项目与游戏官方无关。游戏角色、美术和商标归各自权利人所有。© Cygames, Inc. 如有侵权，请[联系删除](CREDITS.md#权利反馈与移除)。
