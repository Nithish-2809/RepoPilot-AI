
import os

ALLOWED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".java", ".cpp", ".c", ".h",
    ".html", ".css", ".json", ".md",
    ".yml", ".yaml"
}


def is_supported_file(file_path: str) -> bool:
    extension = os.path.splitext(file_path)[1].lower()

    return extension in ALLOWED_EXTENSIONS



IGNORED_DIRECTORIES = {
    "node_modules",
    ".git",
    "dist",
    "build",
    "__pycache__",
    ".venv",
    "venv",
    ".next",
    "coverage"
}


def is_ignored_directory(file_path: str) -> bool:
    parts = file_path.replace("\\", "/").split("/")

    for part in parts[:-1]:
        if part.lower() in IGNORED_DIRECTORIES:
            return True

    return False



