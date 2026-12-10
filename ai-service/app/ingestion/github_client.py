import os
import requests
from dotenv import load_dotenv
import base64
import binascii
load_dotenv() 

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
BASE_URL = os.getenv("GITHUB_API_BASE_URL")

def get_repository_metadata(owner: str, repo: str) -> dict:
    if not owner or not repo or not owner.strip() or not repo.strip():
        raise ValueError("Repository owner and name are required")

    url = f"{BASE_URL.rstrip('/')}/repos/{owner}/{repo}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }
  
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15,
            allow_redirects=False
        )

        response.raise_for_status()
        data = response.json()

        return {
            "id": data["id"],
            "full_name": data["full_name"],
            "description": data.get("description"),
            "default_branch": data["default_branch"],
            "language": data.get("language"),
            "stars": data["stargazers_count"],
            "forks": data["forks_count"],
            "url": data["html_url"]
        }

    except requests.exceptions.Timeout:
        raise RuntimeError("GitHub API request timed out")

    except requests.exceptions.HTTPError as error:
        status = error.response.status_code

        if status == 404:
            raise RuntimeError("Repository not found or not accessible") from error

        if status in (401, 403):
            raise RuntimeError(
                "GitHub access denied, token invalid, or rate limit exceeded"
            ) from error

        raise RuntimeError(
            f"GitHub API returned HTTP {status}"
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError("Failed to communicate with GitHub API") from error

def get_repository_tree(owner: str, repo: str, branch: str) -> dict:
    if not all([owner, repo, branch]):
        raise ValueError("Owner, repository and branch are required")

    url = f"{BASE_URL.rstrip('/')}/repos/{owner}/{repo}/git/trees/{branch}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }


    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    try:
        response = requests.get(
            url,
            headers=headers,
            params={"recursive": "1"},
            timeout=20,
            allow_redirects=False
        )

        response.raise_for_status()
        data = response.json()

        if data.get("truncated", False):
            raise RuntimeError(
                "Repository tree is truncated. Complete analysis is not possible."
            )

        files = []
        directories = []

        for item in data["tree"]:
            if item["type"] == "blob":
                files.append({
                    "path": item["path"],
                    "sha": item["sha"],
                    "size": item.get("size", 0)
                })

            elif item["type"] == "tree":
                directories.append(item["path"])

        return {
            "sha": data["sha"],
            "total_entries": len(data["tree"]),
            "files": files,
            "directories": directories
        }
    
    except requests.exceptions.Timeout as error:
        raise RuntimeError("GitHub tree request timed out") from error

    except requests.exceptions.HTTPError as error:
        status = error.response.status_code
        raise RuntimeError(
            f"Failed to fetch repository tree. HTTP {status}"
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            "Network error while fetching repository tree"
        ) from error

    except (KeyError, TypeError, ValueError) as error:
        raise RuntimeError(
            "Invalid repository tree response from GitHub"
        ) from error

def get_file_content(owner: str, repo: str, file_path: str, branch: str) -> dict:
    if not all([owner, repo, file_path, branch]):
        raise ValueError("Owner, repo, file path and branch are required")

    url = f"{BASE_URL.rstrip('/')}/repos/{owner}/{repo}/contents/{file_path}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    try:
        response = requests.get(
            url,
            headers=headers,
            params={"ref": branch},
            timeout=15,
            allow_redirects=False
        )

        response.raise_for_status()
        data = response.json()

        if data.get("type") != "file":
            raise RuntimeError("Requested path is not a file")

        if data.get("encoding") != "base64":
            raise RuntimeError("Unsupported file encoding")

        encoded_content = data["content"]

        decoded_content = base64.b64decode(
            encoded_content.replace("\n",""),
            validate=True
        ).decode("utf-8")

        return {
            "path": data["path"],
            "sha": data["sha"],
            "size": data["size"],
            "content": decoded_content
        }

    except requests.exceptions.Timeout as error:
        raise RuntimeError("File fetching timed out") from error

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(
            f"GitHub returned HTTP {error.response.status_code}"
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError("Failed to connect to GitHub") from error

    except (KeyError, UnicodeDecodeError, ValueError) as error:
        raise RuntimeError(
            "Invalid or unsupported file content"
        ) from error

