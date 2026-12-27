# Windows 打包说明

这里提供随安装包附带的启动器与 Inno Setup 安装脚本，供检查安装行为。GitHub 自动生成的 Source code 压缩包不含完整运行环境。首次安装请使用[发行页的完整安装包](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe)。

## 安装位置与更新

完整安装包使用 Inno Setup 自带的目录选择页和桌面快捷方式复选框。可选择其他磁盘，也可输入完整路径。请选择独立目录，避免与已有的 Python 环境或工作目录重名。应用数据保存在用户目录中，与安装位置分开。

启动增量更新时，应用传入当前目录。独立运行增量包时，安装器从相同 AppId 的安装记录中获取位置，并检查安装通道和运行库。通过应用内更新触发完整安装时，若找到现有程序，会跳过选目录步骤。不要直接剪切已安装文件夹，避免旧快捷方式和卸载记录失效。

设计参考 [OK-Manager 安装脚本](https://github.com/ok-oldking/ok-manager/blob/1aeaedde6c515ce693bb12a5a9c0b7a37a6c9241/installer/ok-manager.iss)、[VS Code 的 Windows 安装脚本](https://github.com/microsoft/vscode/blob/main/build/win32/code.iss)和 Inno Setup 的 [DisableDirPage](https://jrsoftware.org/ishelp/topic_setup_disabledirpage.htm)、[UsePreviousAppDir](https://jrsoftware.org/ishelp/topic_setup_usepreviousappdir.htm)。

## 构建说明

- Starter.cs 从应用所在目录启动内置 Python。脚本入口为 daily-app/daily_desktop.py。
- setup.iss 使用两组数据。完整安装同时写入 runtime 和 client，增量更新仅替换 client，安装前检查正式版标识和运行库标识。
- 配置、识别模块和对战运行库在完整包内。正式版用户数据保存在 %LOCALAPPDATA%\SVWB-Daily\stable\data。升级前请先退出程序。
- 维护者使用 Inno Setup 6.7.3 和中文消息文件。执行脚本时需要版本、标题、安装通道、安装类型、上游资源、图标、输出路径与版本标识等构建输入。此目录没有签名私钥。
