# Windows 打包说明

这里提供随安装包附带的启动器与 Inno Setup 安装脚本，供检查安装行为。GitHub 自动生成的 Source code 压缩包不含完整运行环境。首次安装请使用[发行页的完整安装包](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe)。

## 换盘

1. 退出助手，备份 `%LOCALAPPDATA%\SVWB-Daily\stable\data`。把这段路径粘贴到资源管理器的地址栏就能打开。
2. 在 Windows 设置里卸载旧版，再运行完整安装包。点「浏览」选一个空文件夹，例如 `D:\Games\SVWB-Daily`。
3. 打开助手，检查设置和任务记录。换盘只改变程序的位置，数据还在原来的用户目录。

## 安装器怎么找原目录

从助手里更新时，助手会把当前路径传给安装器。单独运行增量包时，安装器按 AppId 查找安装记录，再核对更新通道和运行库。已有安装记录时，应用内更新会跳过目录选择页。

设计参考 [OK-Manager 安装脚本](https://github.com/ok-oldking/ok-manager/blob/1aeaedde6c515ce693bb12a5a9c0b7a37a6c9241/installer/ok-manager.iss)、[VS Code 的 Windows 安装脚本](https://github.com/microsoft/vscode/blob/main/build/win32/code.iss)和 Inno Setup 的 [DisableDirPage](https://jrsoftware.org/ishelp/topic_setup_disabledirpage.htm)、[UsePreviousAppDir](https://jrsoftware.org/ishelp/topic_setup_usepreviousappdir.htm)。

## 自动更新

安装版从 GitHub Releases 读取最新正式版。助手核对仓库、版本、通道和更新清单的 Ed25519 签名，再根据运行库标识选择增量包或完整包。下载后核对大小和 SHA-256，启动安装程序前再次核对 SHA-256。

更新不会强制断开设备。任务结束后，若左下角显示「等待空闲」，请在「设备管理」中断开连接。安装时会显示进度，成功后助手自动重开，不会自动连接游戏。使用旧版首次升级时仍需手动确认。

## 构建说明

- Starter.cs 和 StartupPermission.cs 一起编译为 Daily.exe，启动内置 Python 运行 daily-app/daily_desktop.py。启动时申请一次管理员权限，取消后用普通权限打开。在普通权限的快捷方式目标后加 ` --standard` 可跳过申请。
- setup.iss 使用两组数据。完整安装同时写入 runtime 和 client，增量更新仅替换 client，安装前检查正式版标识和运行库标识。
- 配置、识别模块和对战运行库在完整包内。正式版用户数据保存在 %LOCALAPPDATA%\SVWB-Daily\stable\data。升级前请先退出程序。
- 维护者使用 Inno Setup 6.7.3 和中文消息文件。执行脚本时需要版本、标题、安装通道、安装类型、上游资源、图标、输出路径与版本标识等构建输入。此目录没有签名私钥。
