"""预览「关于与声明」窗口，不连接设备，也不加载模型。

在仓库根目录使用 Python 3.12 运行以下命令。

    python -m pip install PySide6-Essentials==6.12.1
    python daily-app/preview_about.py

加上 --check 可在窗口显示后自动检查并退出。
"""
from pathlib import Path
import json
import sys
from types import ModuleType

root = Path(__file__).resolve().parent
config = ModuleType("distribution")
config.CFG = dict(json.loads((root / "release.json").read_bytes()), id="preview")
sys.modules["distribution"] = config
sys.path.insert(0, str(root))
from daily_ui import Dashboard, QWidget, make_app, QDialog


class Preview(QWidget):
    dialog = Dashboard.dialog
    show_about = Dashboard.show_about
    version = config.CFG["version"]


if __name__ == "__main__":
    app = make_app()
    parent = Preview()
    parent.show_about()
    dialog = parent.findChild(QDialog, "aboutDialog")
    dialog.finished.connect(app.quit)
    if "--check" in sys.argv:
        app.processEvents()
        assert dialog.isVisible()
        dialog.close()
        print("About OK", parent.version)
    else:
        sys.exit(app.exec())
