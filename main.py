
import os
import json
from pathlib import Path

PROJECT_DIR = Path("projects")
PROJECT_DIR.mkdir(exist_ok=True)

def list_project_files():
    return [
        str(p.relative_to(PROJECT_DIR))
        for p in PROJECT_DIR.rglob("*")
        if p.is_file()
    ]

def create_project_file(path, content):
    target = (PROJECT_DIR / path).resolve()

    if not target.is_relative_to(PROJECT_DIR.resolve()):
        raise ValueError("Invalid project path")

    if target.exists():
        raise FileExistsError("File already exists")

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")

    return f"Created: {path}"

def read_project_file(path):
    target = (PROJECT_DIR / path).resolve()

    if not target.is_relative_to(PROJECT_DIR.resolve()):
        raise ValueError("Invalid project path")

    if not target.is_file():
        raise FileNotFoundError(path)

    return target.read_text(encoding="utf-8")

if __name__ == "__main__":
    print("CodeForge AI initialized")
    print("Project files:", list_project_files())
