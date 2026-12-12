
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



