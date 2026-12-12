from github_client import get_file_content
from github_client import (get_repository_metadata,get_repository_tree)
from file_filter import filter_repository_files
from file_prioritizer import prioritize_files
from processing_budget import apply_processing_budget
from content_processor import normalize_file
from code_splitter import create_code_documents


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



def prepare_repository(owner, repo):

    metadata = get_repository_metadata(owner, repo)
    branch = metadata["default_branch"]

    tree = get_repository_tree(owner, repo, branch)

    valid_files = filter_repository_files(tree)

    prioritized_files = prioritize_files(valid_files)

    selected_files = apply_processing_budget(prioritized_files)

    fetched_files = fetch_multiple_files(
        owner,
        repo,
        branch,
        selected_files,
        limit=len(selected_files)
    )

    documents = []

    for file in fetched_files:

        normalized = normalize_file(file)

        file_documents = create_code_documents(
            normalized,
            repo=metadata["full_name"],
            branch=branch
        )

        documents.extend(file_documents)

    return {
        "metadata": metadata,
        "total_files": len(tree["files"]),
        "selected_files": len(selected_files),
        "fetched_files": len(fetched_files),
        "documents": documents
    }



if __name__ == "__main__":

    result = prepare_repository("expressjs", "express")

    print("Repository:", result["metadata"]["full_name"])
    print("Total files:", result["total_files"])
    print("Selected files:", result["selected_files"])
    print("Fetched files:", result["fetched_files"])
    print("Documents created:", len(result["documents"]))

    for doc in result["documents"][:3]:
        print(doc.metadata)
        print(doc.page_content[:100])
