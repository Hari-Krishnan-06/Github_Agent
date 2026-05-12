import uuid
import os
from src.agent.graph import create_graph
from langgraph.checkpoint.sqlite import SqliteSaver # <--- New Import

def run_agent():
    os.makedirs("memory", exist_ok=True)
    
    # Wrap everything in the context manager
    with SqliteSaver.from_conn_string("memory/checkpointer.db") as memory:
        
        # Pass memory into the graph creator
        app = create_graph(memory)
        
        config = {"configurable": {"thread_id": str(uuid.uuid4())}}

        print("--- GitHub Maintenance Agent Active ---")
        user_input = input("User: ")

        # PHASE 1: Identification
        for event in app.stream({"user_input": user_input}, config):
            if "identify" in event:
                node_output = event["identify"]
                print(f"\nAgent: {node_output.get('status_message')}")
                
                if not node_output.get("repo_full_name"):
                    print("Agent: Task aborted due to identification failure.")
                    return

        # PHASE 2: Human-in-the-loop
        confirm = input(f"\n[CONFIRMATION REQUIRED] Type 'yes' to delete permanently: ").lower()

        if confirm == "yes":
            print("Agent: Resuming workflow... executing deletion.")
            # Resuming works because the 'memory' connection is still open here!
            for event in app.stream(None, config):
                if "execute" in event:
                    print(f"Agent Result: {event['execute']['status_message']}")
        else:
            print("Agent: Deletion cancelled. State cleared.")

if __name__ == "__main__":
    run_agent()