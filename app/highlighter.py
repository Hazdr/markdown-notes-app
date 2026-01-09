from PyQt6.QtGui import QSyntaxHighlighter, QTextCharFormat, QFont, QColor
from PyQt6.QtCore import QRegularExpression

class MarkdownHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.formats = {}
        self.setup_formats()
        
    def setup_formats(self):
        # Headers
        h1_format = QTextCharFormat()
        h1_format.setFontWeight(QFont.Weight.Bold)
        h1_format.setFontPointSize(24)
        h1_format.setForeground(QColor("#e0e0e0"))
        self.formats["^# (.*)"] = h1_format

        h2_format = QTextCharFormat()
        h2_format.setFontWeight(QFont.Weight.Bold)
        h2_format.setFontPointSize(20)
        h2_format.setForeground(QColor("#e0e0e0"))
        self.formats["^## (.*)"] = h2_format

        h3_format = QTextCharFormat()
        h3_format.setFontWeight(QFont.Weight.Bold)
        h3_format.setFontPointSize(16)
        h3_format.setForeground(QColor("#e0e0e0"))
        self.formats["^### (.*)"] = h3_format

        # Bold
        bold_format = QTextCharFormat()
        bold_format.setFontWeight(QFont.Weight.Bold)
        bold_format.setForeground(QColor("#ffffff"))
        self.formats["\\*\\*.*?\\*\\*"] = bold_format
        self.formats["__.*?__"] = bold_format

        # Italic
        italic_format = QTextCharFormat()
        italic_format.setFontItalic(True)
        self.formats["\\*.*?\\*"] = italic_format
        self.formats["_.*?_"] = italic_format
        
        # Code - Make it more distinct
        code_format = QTextCharFormat()
        code_format.setFontFamilies(["Consolas", "Monospace"])
        code_format.setForeground(QColor("#dcdcaa")) # Light yellow/green for code
        code_format.setBackground(QColor("#3a3a3a")) # Lighter background than main
        
        # Inline code `foo`
        self.formats["`[^`]+`"] = code_format
        
        # Code block fences (```)
        self.formats["^```.*"] = code_format

    def highlightBlock(self, text):
        for pattern, fmt in self.formats.items():
            expression = QRegularExpression(pattern)
            match_iter = expression.globalMatch(text)
            while match_iter.hasNext():
                match = match_iter.next()
                self.setFormat(match.capturedStart(), match.capturedLength(), fmt)
