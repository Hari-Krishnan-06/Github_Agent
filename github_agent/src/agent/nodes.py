
from langchain_google_genai import ChatGoogleGenerativeAI
from src.schema import AgentState
from src.agent.prompts import IDENTIFIER_PROMPT
from src.tools.github_ops import get_repo_details, delete_github_repo
from config import settings
    
# Initialize Gemini 1.5 Pro
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=settings.google_api_key,
    temperature=0  # Set to 0 for consistent, factual extraction
)

def identify_repo_node(state: AgentState):
    """
    Node 1: Uses Gemini to extract the repo name and 
    verifies it against the GitHub API.
    """
    user_msg = state.get("user_input", "")
    
    # Call Gemini to parse the name
    response = llm.invoke([
        ("system", IDENTIFIER_PROMPT),
        ("human", user_msg)
    ])
    
    extracted_name = response.content.strip()

    if extracted_name == "UNKNOWN" or not extracted_name:
        return {
            "repo_full_name": None,
            "status_message": "I couldn't identify the repository name. Please be more specific."
        }

    try:
        # Verify the repo exists before we even ask for confirmation
        details = get_repo_details(extracted_name)
        status = (f"Found Repository: **{details['name']}**\n"
                  f"Description: {details['description']}\n"
                  f"Last Updated: {details['last_updated']}")
        
        return {
            "repo_full_name": details['name'],
            "status_message": status,
            "history": state.get("history", []) + [f"Identified {details['name']}"]
        }
    except Exception as e:
        return {
            "repo_full_name": None,
            "status_message": f"I found the name '{extracted_name}', but GitHub says: {str(e)}"
        }

def execution_node(state: AgentState):
    """
    Node 2: The final action. This only runs if the Human-in-the-loop 
    gate is passed in the main loop.
    """
    target = state.get("repo_full_name")
    
    if not target:
        return {"status_message": "Error: No repository target found in state."}

    # Execute the deletion (or dry-run based on ENVIRONMENT)
    result_msg = delete_github_repo(target)
    
    return {
        "status_message": result_msg,
        "history": state.get("history", []) + [result_msg]
    }