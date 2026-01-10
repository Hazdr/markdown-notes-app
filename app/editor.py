import re
import markdown
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QStackedWidget, 
                             QPlainTextEdit, QFrame)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import pyqtSignal, Qt, QUrl

class Editor(QStackedWidget):
    """
    Editor component with two modes:
    Index 0: View Mode (Rendered HTML with WebEngine)
    Index 1: Edit Mode (Raw Markdown - Plain Text)
    """
    textChanged = pyqtSignal() # Emitted when content changes in Edit mode
    modeChanged = pyqtSignal(bool) # True if Edit, False if View
    
    def __init__(self):
        super().__init__()
        
        # --- Page 0: Reader (View Mode with WebEngine) ---
        self.viewer = QWebEngineView()
        # Set a transparent background to blend with the app theme if needed,
        # though usually we style the body.
        self.viewer.page().setBackgroundColor(Qt.GlobalColor.transparent)
        self.addWidget(self.viewer)
        
        # --- Page 1: Writer (Edit Mode) ---
        self.writer = QPlainTextEdit()
        self.writer.setFrameShape(QFrame.Shape.NoFrame)
        self.writer.setPlaceholderText("Write markdown here...")
        # Removed Highlighter as requested: "textplain edit text biasa"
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
        # We use extensions to support fenced code blocks, tables, etc.
        html_content = markdown.markdown(self.current_markdown, extensions=['fenced_code', 'tables', 'nl2br'])
        
        # VS Code-like CSS
        css = """
        <style>
            body { 
                font-family: 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif; 
                font-size: 14px; 
                line-height: 1.6; 
                color: #cccccc; 
                background-color: #1e1e1e; 
                margin: 0; 
                padding: 20px; 
            }
            
            h1, h2, h3, h4, h5, h6 { 
                color: #ffffff; 
                margin-top: 24px; 
                margin-bottom: 16px; 
                font-weight: 600; 
                line-height: 1.25; 
            }
            h1 { font-size: 2em; border-bottom: 1px solid #383838; padding-bottom: 0.3em; }
            h2 { font-size: 1.5em; border-bottom: 1px solid #383838; padding-bottom: 0.3em; }
            h3 { font-size: 1.25em; }
            
            p { margin-top: 0; margin-bottom: 16px; }
            
            a { color: #3794ff; text-decoration: none; }
            a:hover { text-decoration: underline; }
            
            /* Blockquotes */
            blockquote { 
                margin: 0 0 16px 0; 
                padding: 0 1em; 
                color: #8c8c8c; 
                border-left: 0.25em solid #474747; 
            }
            
            /* Lists */
            ul, ol { padding-left: 2em; margin-bottom: 16px; }
            
            /* Inline Code */
            code { 
                font-family: 'Consolas', 'Courier New', monospace; 
                font-size: 0.9em; 
                color: #ce9178; 
                background-color: #2d2d2d; /* slightly lighter than bg */
                padding: 0.2em 0.4em; 
                border-radius: 3px; 
            }
            
            /* Code Blocks */
            pre { 
                padding: 16px; 
                overflow: auto; 
                font-size: 85%; 
                line-height: 1.45; 
                background-color: #1e1e1e; /* Match VS Code editor bg, usually slightly different in preview but this is clean */
                border-radius: 3px; 
                margin-bottom: 16px; 
                border: 1px solid #303031; /* Subtle border */
            }
            
            /* Fix for code inside pre (reset inline styles) */
            pre code { 
                background-color: transparent; 
                padding: 0; 
                margin: 0; 
                border-radius: 0; 
                color: #d4d4d4; /* Standard light text for blocks */
                font-size: 100%;
                white-space: pre-wrap; /* Wrap long lines */
            }
            
            /* Tables */
            table { 
                border-spacing: 0; 
                border-collapse: collapse; 
                margin-bottom: 16px; 
                width: 100%; 
            }
            table th, table td { 
                padding: 6px 13px; 
                border: 1px solid #474747; 
            }
            table th { 
                background-color: #252526; 
                font-weight: 600; 
            }
            table tr:nth-child(2n) { 
                background-color: #262626; 
            }
            
            hr { 
                height: 1px; 
                padding: 0; 
                margin: 24px 0; 
                background-color: #474747; 
                border: 0; 
            }
            
            /* Scrollbars - Matching global.qss */
            ::-webkit-scrollbar {
                width: 12px;
                height: 12px;
                background-color: #191919;
            }
            ::-webkit-scrollbar-track {
                background-color: #191919;
                border: none;
            }
            ::-webkit-scrollbar-thumb {
                background-color: #424242;
                border-radius: 6px;
                border: 2px solid transparent;
                background-clip: content-box;
            }
            ::-webkit-scrollbar-thumb:hover {
                background-color: #4f4f4f;
            }
            ::-webkit-scrollbar-corner {
                background-color: #191919;
            }
        </style>
        """

        full_html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            {css}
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

