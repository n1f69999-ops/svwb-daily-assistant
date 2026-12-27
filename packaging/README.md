# Windows 打包说明

这里提供随安装包附带的启动器与 Inno Setup 安装脚本，供检查安装行为。GitHub 自动生成的 Source code 压缩包不含完整运行环境。首次安装请使用[发行页的完整安装包](https://github.com/n1f69999-ops/svwb-daily-assistant/releases/latest/download/SVWB-Daily-Setup.exe)。

- Starter.cs 从应用所在目录启动内置 Python。脚本入口为 daily-app/daily_desktop.py。
- setup.iss 使用两组数据。完整安装同时写入 runtime 和 client，增量更新仅替换 client，安装前检查正式版标识和运行库标识。
- 配置、识别模块和对战运行库在完整包内。正式版用户数据保存在 %LOCALAPPDATA%\SVWB-Daily\stable\data。升级前请先退出程序。
- 维护者使用 Inno Setup 6.7.3 和中文消息文件。执行脚本时需要版本、标题、安装通道、安装类型、上游资源、图标、输出路径与版本标识等构建输入。此目录没有签名私钥。
