from PyQt6.QtWidgets import QListWidget, QListWidgetItem, QWidget, QVBoxLayout, QPushButton, QInputDialog, QMessageBox, QMenu
from PyQt6.QtCore import pyqtSignal, Qt

class Sidebar(QWidget):
    file_selected = pyqtSignal(str)
    
    def __init__(self, file_manager):
        super().__init__()
        self.file_manager = file_manager
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # New Note Button
        self.new_btn = QPushButton("+ New Note")
        self.new_btn.clicked.connect(self.create_new_note)
        self.new_btn.setStyleSheet("""
            QPushButton {
                background-color: #0e639c;
                color: white;
                border: none;
                padding: 8px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1177bb;
            }
        """)
        self.layout.addWidget(self.new_btn)
        
        # File List
        self.list_widget = QListWidget()
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.list_widget.customContextMenuRequested.connect(self.show_context_menu)
        self.layout.addWidget(self.list_widget)
        
        self.refresh_files()

    def refresh_files(self):
        self.list_widget.clear()
        files = self.file_manager.list_files()
        for f in files:
            QListWidgetItem(f, self.list_widget)
            
    def on_item_clicked(self, item):
        self.file_selected.emit(item.text())
        
    def create_new_note(self):
        name, ok = QInputDialog.getText(self, "New Note", "Enter note name:")
        if ok and name:
            if self.file_manager.create_file(name):
                self.refresh_files()
            else:
                QMessageBox.warning(self, "Error", "File already exists or invalid name.")

    def show_context_menu(self, position):
        item = self.list_widget.itemAt(position)
        if item:
            menu = QMenu()
            delete_action = menu.addAction("Delete")
            action = menu.exec(self.list_widget.mapToGlobal(position))
            if action == delete_action:
                confirm = QMessageBox.question(self, "Delete", f"Delete {item.text()}?", 
                                             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                if confirm == QMessageBox.StandardButton.Yes:
                    self.file_manager.delete_file(item.text())
                    self.refresh_files()
