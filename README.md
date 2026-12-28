<p align="center">
  <img src="assets/hero.png" width="354" alt="小凤坐在卡牌上，用毛笔勾选每日任务">
</p>

<h1 align="center">影之诗日常助手</h1>

<p align="center"><img src="assets/edition.svg" width="338" alt="v1.3.8 · Windows x64 · 简体和繁体中文"></p>

<h3 align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe">GitHub 下载</a>　·　<a href="https://cnb.cool/n1f69999-ops/svwb-daily-assistant/-/releases/download/v1.3.8/SVWB-Daily-Setup.exe">国内下载（CNB）</a></h3>
<p align="center"><a href="https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest">发行说明</a>　·　<a href="CREDITS.md">引用与致谢</a>　·　<a href="https://github.com/n1f69999-ops/svwb-daily-assistant/issues">反馈问题</a></p>

助手会读取《影之诗》的每日任务，按需选择试用牌组打人机，完成后自动停止并通知你。

> **仅支持 Steam 国际服和国服高清版。** 普通安卓模拟器无法连接。

> [!CAUTION]
> **本软件免费，谨防冒充官方收费。** 本项目供个人学习 Python、计算机视觉和界面自动化。使用自动化工具可能导致账号被封禁，人机模式也有风险。[国际服使用协议](https://shadowverse-wb.com/cht/terms/)的禁止事项第 16 项涉及影响服务的外部工具的制作、使用和分发。请遵守所在区服的实际规则。

## 怎么用

1. 下载 `SVWB-Daily-Setup.exe`，双击安装。想装到 D 盘，点「浏览」选个空文件夹。需要 Windows 10 或 11（64 位），建议预留 4 GB。
2. 打开游戏，停在首页。回到助手的「设备管理」，选择对应的游戏窗口，点击连接。
3. 建议先用「只读任务」核对进度。**自动刷新会用掉游戏里的换任务机会。** 只想打人机，可以单独设连战局数。

### 游戏怎么设置

在游戏的「操作 → 鼠标 / 键盘设置 → 对战」里，把卡牌详情改为 **左键点击**，避免鼠标经过卡牌时弹出详情。

开始任务或连战后，游戏会转到后台。**请勿切回游戏或最小化游戏窗口。** 想自己操作时，先在助手里点「停止运行」。

| 客户端 | 游戏语言 | 窗口分辨率 |
| --- | --- | --- |
| Steam 国际服 | 繁体中文 | 1280 × 720 |
| 国服高清版（MuMu模拟器x影之诗高清版） | 简体中文 | 1280 × 720 或 1920 × 1080 |

国服请使用专用高清版客户端。每个版本只开一个窗口，保持窗口模式，不要最大化。

启动助手时，Windows 会询问是否允许管理员权限。选「否」也能打开。如果游戏权限高于助手，设备管理会显示「仅截图」。此时可以手动打开任务页再点「只读任务」。要自动操作，请用普通权限打开游戏，或在「设备管理」里选择「以管理员身份重启助手」，然后重新连接。

默认使用「后台透明」，停止后恢复窗口。想看对局或遇到黑屏，可以先断开，改选「后台可见」再连接。可见模式下拖牌时窗口可能闪动。

<details>
<summary>查看「关于与声明」窗口</summary>

<p align="center"><img src="assets/about.png" width="540" alt="关于与声明窗口"></p>

</details>

## 更新和换盘

从 1.3.7 起，助手会自动比较 GitHub 和 CNB 的版本与下载速度。也可以在左下角指定线路。中途掉线后，再次检查更新会接着下载同一个包。旧版本连不上 GitHub 时，可从[国内镜像](https://cnb.cool/n1f69999-ops/svwb-daily-assistant/-/releases)下载完整安装包覆盖安装。

- **自动更新**　从 1.2.0 起，安装版启动后和每小时都会检查正式版。新版下载并校验后，助手会等任务结束、设备断开，再装回原目录并重启。左下角可以取消「自动更新」。
- **手动更新**　点击「检查更新」，或在[发行页](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest)下载 `SVWB-Daily-Update.exe`。从 1.0.0 或 1.0.1 升级时仍需按旧版提示确认。
- **换盘**　[备份记录](packaging/README.md#换盘)后退出助手，卸载旧版，再用完整安装包选新目录。测试版和正式版各自保存记录。
- **校验文件**　Windows 安装包没有发布者签名。可在[发行页](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest)核对 SHA-256。助手用 `update.json` 验证更新清单的签名。

## 反馈问题

[提交问题](https://github.com/n1f69999-ops/svwb-daily-assistant/issues/new)时，请写清助手版本、客户端、窗口分辨率和卡在哪一步。运行记录保存在本机，默认只导出文字。上传前请遮住玩家名、账号和设备地址。

## 源码

仓库里有[界面代码](daily-app/)、[启动器和安装脚本](packaging/)。GitHub 的 Source code 压缩包不能直接运行。只想看「关于与声明」窗口，可以按[预览脚本](daily-app/preview_about.py)开头的步骤操作。

感谢 SWB-RL、SWB-project、MaaFramework、MaaSVWB、wb-reader 等项目。详见[引用与许可](CREDITS.md)。

本项目与游戏官方无关。游戏角色、美术和商标归各自权利人所有。© Cygames, Inc. 如有侵权，请[联系删除](CREDITS.md#权利反馈与移除)。
