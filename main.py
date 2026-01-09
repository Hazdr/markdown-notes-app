import sys
from PyQt6.QtWidgets import QApplication
from app.main_window import MainWindow
from pathlib import Path

def main():
    app = QApplication(sys.argv)
    
    # Load stylesheet
    style_path = Path("styles/global.qss")
    if style_path.exists():
        with open(style_path, "r") as f:
            app.setStyleSheet(f.read())
            
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
