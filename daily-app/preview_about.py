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
from daily_ui import Dashboard, QWidget, make_app, QDialog, QPushButton
from PySide6.QtCore import QTimer


class Preview(QWidget):
    base = root
    dialog = Dashboard.dialog
    show_about = Dashboard.show_about
    version = config.CFG["version"]


if __name__ == "__main__":
    app = make_app()
    app.setQuitOnLastWindowClosed(False)
    parent = Preview()
    parent.resize(640, 460)
    parent.move(app.primaryScreen().availableGeometry().center() - parent.rect().center())
    parent.show_about()
    dialog = parent.findChild(QDialog, "aboutDialog")
    dialog.rejected.connect(app.quit)
    def wait_for_tips():
        parent.usage_tips.finished.connect(app.quit)
    dialog.accepted.connect(lambda: QTimer.singleShot(0, wait_for_tips))
    if "--check" in sys.argv:
        app.processEvents()
        assert dialog.isVisible()
        next(b for b in dialog.findChildren(QPushButton) if b.accessibleName() == "使用提示").click()
        app.processEvents()
        assert parent.usage_tips.isVisible()
        parent.usage_tips.accept()
        print("About and tips OK", parent.version)
    else:
        sys.exit(app.exec())
