import logging
import sys

def setup_logger():
    """Configures a standard logger for the agent's actions."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger("github-cleaner")

def format_confirmation_message(repo_details: dict) -> str:
    """
    Formats the repo data into a clear warning block for the user.
    """
    return (
        f"\n{'!'*20} WARNING {'!'*20}\n"
        f"Target: {repo_details['name']}\n"
        f"URL: {repo_details['url']}\n"
        f"Stars: {repo_details['stars']}\n"
        f"Last Active: {repo_details['last_updated']}\n"
        f"{'!'*49}\n"
    )

def validate_repo_format(repo_str: str) -> bool:
    """
    Basic check to ensure the string looks like 'owner/repo'.
    """
    return "/" in repo_str and len(repo_str.split("/")) == 2