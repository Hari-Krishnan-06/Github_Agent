import os
from github import Github
from github.GithubException import GithubException
from config import settings

def get_github_client():
    """Initializes the GitHub client using the token from settings."""
    if not settings.github_token:
        raise ValueError("GITHUB_TOKEN is missing in the environment configuration.")
    return Github(settings.github_token)

def get_repo_details(repo_name: str):
    """
    Fetches repository metadata. 
    Used by the Identify Node to verify a repo exists before asking for confirmation.
    """
    try:
        g = get_github_client()
        repo = g.get_repo(repo_name)
        return {
            "name": repo.full_name,
            "description": repo.description or "No description provided.",
            "stars": repo.stargazers_count,
            "last_updated": repo.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
            "url": repo.html_url
        }
    except GithubException as e:
        if e.status == 404:
            raise Exception(f"Repository '{repo_name}' not found.")
        raise Exception(f"GitHub API Error: {e.data.get('message')}")

def delete_github_repo(repo_name: str):
    """
    Executes the deletion. 
    Contains a critical safety check for the development environment.
    """
    try:
        g = get_github_client()
        repo = g.get_repo(repo_name)

        # SAFETY CHECK
        if settings.environment.lower() == "development":
            return f"[DRY RUN SUCCESS] Verified '{repo_name}'. In production, this would be deleted."

        # ACTUAL DELETION
        repo.delete()
        return f"SUCCESS: Repository '{repo_name}' has been permanently deleted."

    except GithubException as e:
        return f"FAILED: Could not delete '{repo_name}'. Error: {e.data.get('message')}"