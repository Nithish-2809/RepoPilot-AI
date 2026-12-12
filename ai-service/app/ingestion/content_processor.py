
import os

LANGUAGE_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".java": "java",
    ".cpp": "cpp",
    ".c": "c",
    ".h": "cpp",
    ".html": "html",
    ".css": "css",
    ".json": "json",
    ".md": "markdown",
    ".yml": "yaml",
    ".yaml": "yaml"
}


def normalize_file(file: dict) -> dict:

    path = file["path"]
    content = file["content"]

    extension = os.path.splitext(path)[1].lower()

    return {
        "file_path": path,
        "language": LANGUAGE_MAP.get(extension, "text"),
        "size": file.get("size", len(content.encode("utf-8"))),
        "content": content
    }


