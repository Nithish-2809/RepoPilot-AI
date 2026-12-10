import os
import requests
from dotenv import load_dotenv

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


if __name__ == "__main__":
    try:
        result = get_repository_metadata("expressjs", "express")
        print(result)
    except RuntimeError as error:
        print(f"Error: {error}")