import os

IMPORTANT_FILES = {
    "readme.md",
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "cargo.toml",
    "go.mod"
}

ENTRY_FILES = {
    "index.js",
    "index.ts",
    "main.py",
    "main.js",
    "app.py",
    "app.js",
    "server.js",
    "server.py"
}

SOURCE_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".java", ".cpp", ".c", ".h"
}


def get_file_priority(path: str) -> int:

    path = path.replace("\\", "/").lower()
    filename = path.split("/")[-1]
    extension = os.path.splitext(filename)[1]

    if filename in IMPORTANT_FILES:
        return 1

    if filename in ENTRY_FILES:
        return 2

    if extension in SOURCE_EXTENSIONS:
        return 3

    if path.startswith(".github/"):
        return 5

    return 4


def prioritize_files(files: list) -> list:

    return sorted(
        files,
        key=lambda file: (
            get_file_priority(file["path"]),
            file["path"]
        )
    )


