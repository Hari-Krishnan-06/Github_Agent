from langgraph.graph import StateGraph, END
from src.agent.nodes import identify_repo_node, execution_node
from src.schema import AgentState

def create_graph(checkpointer): # <--- Add this argument
    workflow = StateGraph(AgentState)

    workflow.add_node("identify", identify_repo_node)
    workflow.add_node("execute", execution_node)

    workflow.set_entry_point("identify")
    workflow.add_edge("identify", "execute")
    workflow.add_edge("execute", END)

    # Return the compiled workflow using the passed-in checkpointer
    return workflow.compile(checkpointer=checkpointer, interrupt_before=["execute"])