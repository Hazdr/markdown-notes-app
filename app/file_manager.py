import os
from pathlib import Path

class FileManager:
    def __init__(self, base_dir="notes"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
    
    def list_files(self):
        return sorted([f.name for f in self.base_dir.glob("*.md")])
    
    def read_file(self, filename):
        file_path = self.base_dir / filename
        if file_path.exists():
            return file_path.read_text(encoding="utf-8")
        return ""
    
    def save_file(self, filename, content):
        file_path = self.base_dir / filename
        file_path.write_text(content, encoding="utf-8")
    
    def delete_file(self, filename):
        file_path = self.base_dir / filename
        if file_path.exists():
            file_path.unlink()
            return True
        return False
        
    def create_file(self, filename):
        if not filename.endswith(".md"):
            filename += ".md"
        file_path = self.base_dir / filename
        if not file_path.exists():
            file_path.touch()
            return True
        return False
