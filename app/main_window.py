from PyQt6.QtWidgets import QMainWindow, QSplitter, QWidget, QVBoxLayout, QPushButton, QHBoxLayout
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import Qt, QSize
from app.file_manager import FileManager
from app.sidebar import Sidebar
from app.editor import Editor

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Markdown Notes")
        self.resize(1000, 700)
        
        # Central Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.file_manager = FileManager()
        self.sidebar = Sidebar(self.file_manager)
        
        # Right Side (Editor Container)
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(0)
        
        # Toolbar
        self.toolbar_layout = QHBoxLayout()
        self.toolbar_layout.setContentsMargins(10, 5, 20, 5)
        
        self.toggle_btn = QPushButton("Edit Note")
        self.toggle_btn.setCheckable(True)
        self.toggle_btn.setFixedWidth(100)
        self.toggle_btn.clicked.connect(self.toggle_edit_mode)
        self.toggle_btn.setStyleSheet("""
            QPushButton {
                background-color: #2d2d2d;
                color: #e0e0e0;
                border: 1px solid #3e3e3e;
                border-radius: 4px;
                padding: 6px;
            }
            QPushButton:hover {
                background-color: #3e3e3e;
            }
            QPushButton:checked {
                background-color: #0e639c;
                border-color: #0e639c;
                color: white;
            }
        """)
        
        self.toolbar_layout.addStretch()
        self.toolbar_layout.addWidget(self.toggle_btn)
        right_layout.addLayout(self.toolbar_layout)

        self.editor = Editor()
        self.editor.modeChanged.connect(self.on_mode_changed)
        right_layout.addWidget(self.editor)
        
        # Layout Splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.addWidget(self.sidebar)
        splitter.addWidget(right_widget)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 4)
        
        layout.addWidget(splitter)
        
        self.sidebar.file_selected.connect(self.load_file)
        self.editor.textChanged.connect(self.save_current_file)
        
        self.current_file = None

    def load_file(self, filename):
        self.current_file = filename
        content = self.file_manager.read_file(filename)
        self.editor.blockSignals(True)
        self.editor.set_markdown(content) # Use set_markdown logic
        self.editor.blockSignals(False)
        
        # Reset to View mode on load
        if self.editor.is_editing:
            self.editor.toggle_mode()
        
    def save_current_file(self):
        if self.current_file:
            self.file_manager.save_file(self.current_file, self.editor.get_markdown())

    def toggle_edit_mode(self):
        is_editing = self.editor.toggle_mode()
        # If we just switched to View (is_editing=False), save!
        if not is_editing:
            self.save_current_file()
            
    def on_mode_changed(self, is_editing):
        if is_editing:
            self.toggle_btn.setText("Done")
            self.toggle_btn.setChecked(True)
        else:
            self.toggle_btn.setText("Edit Note")
            self.toggle_btn.setChecked(False)
