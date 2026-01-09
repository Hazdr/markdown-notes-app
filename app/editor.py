import markdown
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QStackedWidget, QTextBrowser, 
                             QPlainTextEdit, QFrame)
from PyQt6.QtCore import pyqtSignal, Qt
from app.highlighter import MarkdownHighlighter

class Editor(QStackedWidget):
    """
    Editor component with two modes:
    Index 0: View Mode (Rendered HTML)
    Index 1: Edit Mode (Raw Markdown)
    """
    textChanged = pyqtSignal() # Emitted when content changes in Edit mode
    modeChanged = pyqtSignal(bool) # True if Edit, False if View
    
    def __init__(self):
        super().__init__()
        
        # --- Page 0: Reader (View Mode) ---
        self.viewer = QTextBrowser()
        self.viewer.setOpenExternalLinks(True)
        self.viewer.setFrameShape(QFrame.Shape.NoFrame)
        self.addWidget(self.viewer)
        
        # --- Page 1: Writer (Edit Mode) ---
        self.writer = QPlainTextEdit()
        self.writer.setFrameShape(QFrame.Shape.NoFrame)
        self.writer.setPlaceholderText("Write markdown here...")
        self.highlighter = MarkdownHighlighter(self.writer.document())
        self.writer.textChanged.connect(self.textChanged.emit)
        self.addWidget(self.writer)
        
        self.current_markdown = ""
        self.is_editing = False

    def set_markdown(self, text):
        """Sets the content of the editor (updates both views)"""
        self.current_markdown = text
        self.writer.setPlainText(text)
        self.refresh_viewer()

    def get_markdown(self):
        """Returns the current markdown text"""
        if self.is_editing:
            return self.writer.toPlainText()
        return self.current_markdown

    def refresh_viewer(self):
        """Updates the HTML view from current markdown"""
        html_content = markdown.markdown(self.current_markdown, extensions=['fenced_code', 'tables'])
        
        # Add some basic CSS wrapper if needed, or rely on global.qss
        # But QTextBrowser needs some help with default margins sometimes
        full_html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: 'Segoe UI', sans-serif; color: #e0e0e0; background-color: #1e1e1e; }}
                h1 {{ font-size: 28px; font-weight: bold; margin: 20px 0 10px 0; color: #ffffff; }}
                h2 {{ font-size: 24px; font-weight: bold; margin: 15px 0 10px 0; color: #ffffff; }}
                h3 {{ font-size: 20px; font-weight: bold; margin: 10px 0 8px 0; color: #ffffff; }}
                p {{ line-height: 1.6; margin-bottom: 10px; font-size: 16px; }}
                
                /* Code Blocks */
                pre {{ 
                    background-color: #2d2d2d; 
                    color: #dcdcaa;
                    padding: 15px; 
                    border-radius: 5px; 
                    margin: 10px 0;
                    font-family: 'Consolas', monospace;
                }}
                code {{ 
                    font-family: 'Consolas', monospace; 
                    background-color: #2d2d2d;  /* Inline code bg */
                    color: #dcdcaa;
                }}
                
                /* Blockquotes */
                blockquote {{ 
                    border-left: 4px solid #0e639c; 
                    background-color: #252526;
                    padding: 10px; 
                    color: #cccccc; 
                    margin: 10px 0; 
                }}
                
                a {{ color: #4daafc; text-decoration: none; }}
            </style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """
        self.viewer.setHtml(full_html)

    def toggle_mode(self):
        """Switches between View and Edit mode"""
        if self.is_editing:
            # Switching from Edit -> View
            # Update internal state
            self.current_markdown = self.writer.toPlainText()
            self.refresh_viewer()
            self.setCurrentIndex(0) # Show Viewer
            self.is_editing = False
        else:
            # Switching from View -> Edit
            # Update writer (just in case)
            self.writer.setPlainText(self.current_markdown)
            self.setCurrentIndex(1) # Show Writer
            self.is_editing = True
            self.writer.setFocus()
            
        self.modeChanged.emit(self.is_editing)
        return self.is_editing
