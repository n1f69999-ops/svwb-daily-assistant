"""Open the real About dialog without connecting to a device or loading a model."""
from pathlib import Path
import json
import sys
from types import ModuleType

root = Path(__file__).resolve().parent
config = ModuleType("distribution")
config.CFG = dict(json.loads((root / "release.json").read_bytes()), id="preview")
sys.modules["distribution"] = config
sys.path.insert(0, str(root / "daily-app"))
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
