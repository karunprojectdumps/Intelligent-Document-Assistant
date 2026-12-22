
from typing import TypedDict, List, Dict, Any

from langgraph.graph import StateGraph, START, END

from agents.retriever_agent import retriever_agent
from agents.answer_agent import answer_agent
from agents.validator_agent import validator_agent


MAX_RETRIES = 2


class AgentState(TypedDict, total=False):
    question: str
    context: str
    sources: List[Dict[str, Any]]
    answer: str
    is_valid: bool
    validation_result: str
    retry_count: int
    retry_feedback: str


# Orchestrator node
def orchestrator_agent(state):

    print("\n[Orchestrator] Starting workflow...")

    return {}


# Decide the next step
def route_after_validation(state):

    if state["is_valid"]:
        print("\n[Orchestrator] Answer approved.")
        return "finish"

    if state["retry_count"] >= MAX_RETRIES:
        print("\n[Orchestrator] Maximum retries reached.")
        return "finish"

    print("\n[Orchestrator] Sending answer for retry...")

    return "retry"


# Build graph
workflow = StateGraph(AgentState)

workflow.add_node("orchestrator", orchestrator_agent)
workflow.add_node("retriever", retriever_agent)
workflow.add_node("answer", answer_agent)
workflow.add_node("validator", validator_agent)

# Main execution
workflow.add_edge(START, "orchestrator")
workflow.add_edge("orchestrator", "retriever")
workflow.add_edge("retriever", "answer")
workflow.add_edge("answer", "validator")

# Conditional routing
workflow.add_conditional_edges(
    "validator",
    route_after_validation,
    {
        "retry": "answer",
        "finish": END
    }
)

# Compile workflow
multi_agent_app = workflow.compile()


def run_multi_agent(question):

    result = multi_agent_app.invoke({
        "question": question,
        "retry_count": 0,
        "retry_feedback": ""
    })

    print("\n========== FINAL ANSWER ==========")
    print(result["answer"])

    print("\n========== VALIDATION ==========")
    print(result["validation_result"])

    print("\nTotal retries:", result["retry_count"])

    print("\n========== SOURCES ==========")

    for source in result["sources"]:
        print(
            "File:", source["source"],
            "| Page:", source["page"]
        )
    return result


if __name__ == "__main__":

    question = input("\nAsk your document assistant: ")

    run_multi_agent(question)
