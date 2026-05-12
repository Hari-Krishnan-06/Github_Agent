from typing import TypedDict, List, Optional, Annotated
import operator

class AgentState(TypedDict):
    """
    Represents the state of our GitHub Cleaner agent.
    """
    
    # The raw text from the user (e.g., "Delete my test repo")
    user_input: str
    repo_full_name: Optional[str]
    status_message: str
    is_confirmed: bool
    history: Annotated[List[str], operator.add]