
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



IGNORED_FILES = {
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "poetry.lock",
    "Cargo.lock"
}

MAX_FILE_SIZE = 100 * 1024  # 100 KB


def is_valid_file(file_path: str, size: int) -> bool:

    file_name = file_path.replace("\\", "/").split("/")[-1]

    if file_name.lower() in IGNORED_FILES:
        return False

    if size > MAX_FILE_SIZE:
        return False

    if not is_supported_file(file_path):
        return False

    if is_ignored_directory(file_path):
        return False

    return True


def filter_repository_files(tree_data: dict) -> list:

    valid_files = []

    for file in tree_data["files"]:

        path = file["path"]
        size = file.get("size", 0)

        if is_valid_file(path, size):
            valid_files.append(file)

    return valid_files


