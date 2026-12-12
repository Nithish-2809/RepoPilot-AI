from github_client import get_file_content
from github_client import (get_repository_metadata,get_repository_tree)
from file_filter import filter_repository_files


def fetch_multiple_files(owner, repo, branch, files, limit=5):

    results = []

    for file in files[:limit]:

        path = file["path"]

        try:
            content = get_file_content(
                owner, repo, path, branch
            )

            results.append(content)

        except Exception as e:
            print(f"Failed to fetch {path}: {e}")

    return results






def ingest_repository(owner, repo, limit=5):

    # Step 1: Get repository details
    metadata = get_repository_metadata(owner, repo)

    branch = metadata["default_branch"]

    # Step 2: Get repository tree
    tree = get_repository_tree(owner, repo, branch)

    # Step 3: Filter unwanted files
    valid_files = filter_repository_files(tree)

    # Step 4: Fetch actual source code
    contents = fetch_multiple_files(
        owner, repo, branch, valid_files, limit
    )

    # Step 5: Return everything together
    return {
        "metadata": metadata,
        "total_files": len(tree["files"]),
        "valid_files": len(valid_files),
        "fetched_files": contents
    }



