import sys
from PySide6.QtWidgets import QApplication
from ui import DrishtiWindow


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = DrishtiWindow()
    window.show()

    sys.exit(app.exec())