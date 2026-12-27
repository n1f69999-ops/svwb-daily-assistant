# 引用、致谢与权利说明

影之诗日常助手是非官方项目，与 Cygames、网易以及下列项目的维护者没有隶属或赞助关系。列出项目表示使用或参考过相应工作，不表示获得对方背书。程序、权重、游戏数据与图像分别适用各自的许可。

## Contributors · 贡献者

- [n1f69999-ops](https://github.com/n1f69999-ops) · 项目作者和维护者，负责产品设计、对局实测与发行决策。
- [OpenAI Codex](https://openai.com/codex/) · AI 编程助手，协助编写代码、调试、测试和整理文档。此处为工具署名，不代表 OpenAI 参与运营或为本项目背书。

## 本项目的工作

我们负责每日任务识别和进度复核、试用牌组调度、对战状态记忆、模型与操控端的衔接、重复动作保护、设备界面、日志、通知及 Windows 更新流程。界面参考了桌面自动化工具常见的侧栏布局。以下条目说明完整安装包所用组件和设计参考。第三方代码的声明只适用于相应部分。

## 对战、推理与设备

| 上游与版本 | 使用或参考的部分 | 范围和声明 |
| --- | --- | --- |
| [SWB-RL · jacklee12312](https://github.com/jacklee12312/SWB-RL/tree/193e704ad46d81c9f7e0a017cf58f722e2fd3f7a) | 规则模拟、训练环境、卡牌数据结构 | [MIT](https://github.com/jacklee12312/SWB-RL/blob/193e704ad46d81c9f7e0a017cf58f722e2fd3f7a/LICENSE)，[游戏内容另计](https://github.com/jacklee12312/SWB-RL/blob/193e704ad46d81c9f7e0a017cf58f722e2fd3f7a/THIRD_PARTY_NOTICES.md) |
| [SWB-project · jacklee12312](https://github.com/jacklee12312/SWB-project/tree/1cebef76a73a94dc3267e22cf4ee76a014a13f32) | V9 推理、研究参考、训练基底及 Rust 引擎 | [pov91-runtime 的 MIT 文件](https://github.com/jacklee12312/SWB-project/blob/1cebef76a73a94dc3267e22cf4ee76a014a13f32/research/overnight_20261210/raw/pov91-runtime/LICENSE)限对应组件。其他脚本与模型另计 |
| [MaaFramework · MaaXYZ](https://github.com/MaaXYZ/MaaFramework) | 5.12.3，设备发现、截图与输入通道 | [LGPLv3](https://github.com/MaaXYZ/MaaFramework/blob/main/LICENSE.md)，连带依赖分别核对 |
| [MaaSVWB · allenx555](https://github.com/allenx555/MaaSVWB/tree/79386fb21500430119debcdd1e241082fbade31d) | 对战界面识别与动作流程适配 | [MIT](https://github.com/allenx555/MaaSVWB/blob/79386fb21500430119debcdd1e241082fbade31d/LICENSE) |
| [Svb_Byd_Deck_Auto · DaydreamStarRiver](https://github.com/DaydreamStarRiver/Svb_Byd_Deck_Auto/tree/c5f71c86c2852416c668d867659ee98e6b37ee38) | 直接调用随从扫描函数和颜色配置 | [GPLv3](https://github.com/DaydreamStarRiver/Svb_Byd_Deck_Auto/blob/c5f71c86c2852416c668d867659ee98e6b37ee38/LICENSE) |
| [wb-reader · kaku-z](https://github.com/kaku-z/wb-reader/tree/4b6020719454c363471910619a63528ac08d0ebb) | 随从位置、数字和标记识别 | 未核实项目及 ONNX 权重的再分发许可 |
| [Shadowverse WB Replay Reviewer · inari-1234](https://github.com/inari-1234/shadowverse-wb-replay-reviewer/tree/f85a66635ec202553c37cbeadb94b245c31b17cf) | 战斗状态识别脚本 | 未核实文件的再分发许可 |
| [svb-auto · Riften](https://github.com/Riften/svb-auto/tree/ca42e0f2e74c96bb4e7413d65886de4c20949bbf) | 对战流程与识别实现参考 | [MIT](https://github.com/Riften/svb-auto/blob/ca42e0f2e74c96bb4e7413d65886de4c20949bbf/LICENCE)，游戏截图另计 |
| [WBColorCommentator 设计文档](https://github.com/numbero1240/WBColorCommentator-docs/blob/main/DESIGN.md) | 参考攻防数值的颜色与位置关系 | 方法参考 |

## 界面与发行

- [ok-ww](https://github.com/ok-oldking/ok-wuthering-waves/blob/41c879dca7af532b90fa5dd7fda247bc1e8a1bea/config.py#L288-L298) 提供了三段式风险提示的参考。[任务图标目录](https://github.com/ok-oldking/ok-wuthering-waves/tree/41c879dca7af532b90fa5dd7fda247bc1e8a1bea/icons/tasks)启发了素材来源记录。感谢用户提供界面示例。
- [ALAS](https://github.com/LmeSzinc/AzurLaneAutoScript/tree/c2905a574e1be21d385e7d92aed2fc98d7dbb3b2) 提供桌面自动化交互及分区服资源组织参考。以上两项为设计参考，未打包这两个应用。
- [Qt for Python](https://doc.qt.io/qtforpython-6/) 提供窗口与布局。界面卡片参考 Eric Jacques 的 PySide6 Fluent UI 模板（MIT）。[Lucide](https://lucide.dev/license) 图标及 Feather 衍生部分保留 ISC 和 MIT 通知。
- 完整环境使用 [Python](https://www.python.org/)、[NumPy](https://numpy.org/)、[OpenCV](https://opencv.org/)、[RapidOCR](https://github.com/RapidAI/RapidOCR)、[ONNX Runtime](https://onnxruntime.ai/)、[PyTorch](https://pytorch.org/) 和 [Node.js](https://nodejs.org/)。Windows 打包使用 [Inno Setup](https://jrsoftware.org/isinfo.php)。具体组件随各发行文件的清单核对。

## 完整安装包中的源文件与声明

- 助手及所用 Python 模块以源码形式安装。日常流程位于 daily-app，共用识别逻辑位于 rabbit-app。安装包包含经适配的上游 Python 文件。启动器和安装脚本位于 notices/source。
- [Qt for Python 源码](https://code.qt.io/cgit/pyside/pyside-setup.git/)、[Qt 源码归档](https://download.qt.io/archive/qt/)、[MaaFramework 源码及发行记录](https://github.com/MaaXYZ/MaaFramework/releases)。本版 Qt for Python 6.12.1、MaaFramework 5.12.3 分别以独立运行库加载。保留适用许可下修改、调试与替换库的权利。
- 安装目录 notices 中的声明及各依赖目录的许可证应一并保留。尚未确认的授权包括部分第三方读屏代码、权重和图像。此处提供出处和使用范围，不代表权利人已批准本项目的分发。

## 素材及商标

《Shadowverse: Worlds Beyond》及其标志为 Cygames 的商标。© Cygames, Inc. 游戏角色、卡面、文字与截图归各自权利人所有。完整环境的应用图标参考 [Shadowverse EVOLVE BP08-LD03](https://shadowverse-evolve.com/cardlist/?cardno=BP08-LD03)，相关美术权利归 Cygames、Bushiroad 及相应权利人。识别图像来源包括游戏画面、官方卡图和[社区卡图索引](https://sva.hypd.asia/)。本项目不对上述作品重新授权。

请查阅[游戏使用协议](https://shadowverse-wb.com/cht/terms/)、[粉丝素材规范](https://shadowverse-wb.com/cht/guideline/)及 [EVOLVE 相关指引](https://shadowverse-evolve.com/guidelines/)。自动化工具有账号受限或封禁风险。注明来源不代表获得许可。

主图根据用户提供的既有 AI 绘图参考重新绘制，未使用 MaaFramework 的原图或标志。仓库附有 [Fluent 组件模板许可](daily-app/ui-assets/Fluent-LICENSE.txt) 和 [Lucide 图标及 Feather 衍生图标许可](daily-app/ui-assets/Lucide-LICENSE.txt)。Windows 安装包的来源信息与许可文本在安装目录下的 notices、daily-app/ui-assets、各上游工程目录和运行库对应目录。

## 权利反馈与移除

如有侵权，请通过 [GitHub Issues](https://github.com/n1f69999-ops/svwb-daily-assistant/issues/new) 联系维护者，注明涉及的版本、文件或页面、权利来源链接及希望采取的措施。收到后会尽快核实，必要时下架、移除或更正。请勿公开上传证件、账号凭据或其他敏感信息。
