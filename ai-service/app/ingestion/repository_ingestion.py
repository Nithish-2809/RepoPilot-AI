from github_client import get_file_content
from github_client import get_repository_tree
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





