---
description: How to push the current project to Git using GitHub CLI
---

# Git Push Workflow (GH CLI)

This workflow uses the GitHub CLI (`gh`) to create and push the repository.

1.  **Initialize Git**
    ```bash
    git init
    ```

2.  **Create .gitignore**
    ```bash
    echo ".venv/" > .gitignore
    echo "__pycache__/" >> .gitignore
    echo "*.pyc" >> .gitignore
    echo ".idea/" >> .gitignore
    echo ".vscode/" >> .gitignore
    ```

3.  **Commit Changes**
    ```bash
    git add .
    git commit -m "Initial commit of Markdown Notes App"
    ```

4.  **Create and Push to GitHub**
    Creates a public repository named `markdown-notes-app` and pushes the current code.
    ```bash
    gh repo create markdown-notes-app --public --source=. --remote=origin --push
    ```
