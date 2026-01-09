# Markdown Notes App

A dual-mode Markdown editor built with **Python**, **PyQt6**, and **uv**.

## Features

### 1. Dual Mode Editor
- **View Mode**: Displays the note as fully rendered HTML. This is the default mode for reading.
- **Edit Mode**: Clicking "Edit Note" switches to a raw text editor with syntax highlighting.
- **Toggle**: Use the "Edit Note" / "Done" button in the toolbar to switch modes. Changes are saved automatically when switching back to View.

### 2. File Management
- **Sidebar**: Lists all `.md` files in the `notes/` directory.
- **Context Menu**: Right-click to **Delete** notes.
- **New Note**: Simple button to create notes.

### 3. Modern Dark UI
- **Theme**: Custom Dark Mode.
- **Full Control**: Edit raw markdown for precise control, view beautiful results.

---

## Supported Markdown Syntax

Use the **Edit Mode** to type these standard markdown codes.

### Headers
```markdown
# Heading 1
## Heading 2
### Heading 3
```

### Styling
```markdown
**Bold Text**
*Italic Text*
```

### Quotes
```markdown
> This is a blockquote
```

### Code
Inline code: `print("Hello")`
```markdown
`print("Hello")`
```

Code Blocks:
```markdown
\```python
def hello():
    print("world")
\```
```

### Lists
```markdown
- Item 1
- Item 2
  - Subitem
```

### Links
```markdown
[OpenAI](https://openai.com)
```

## Running the App

1. Ensure you have `uv` installed.
2. Run the application:
```powershell
uv run python main.py
```
