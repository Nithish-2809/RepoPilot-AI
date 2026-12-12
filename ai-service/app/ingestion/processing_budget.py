
MAX_FILES = 30
MAX_TOTAL_BYTES = 500 * 1024


def apply_processing_budget(files: list) -> list:

    selected_files = []
    total_bytes = 0

    for file in files:

        size = file.get("size")

        if size is None:
            continue

        if len(selected_files) >= MAX_FILES:
            break

        if total_bytes + size > MAX_TOTAL_BYTES:
            continue

        selected_files.append(file)
        total_bytes += size

    return selected_files



