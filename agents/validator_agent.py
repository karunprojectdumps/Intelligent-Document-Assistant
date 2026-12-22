
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def validator_agent(state):

    print("\n[Validation Agent] Validating answer...")

    validation_prompt = f"""
You are an answer validation agent.

Check whether the answer is supported by the given context.

Context:
{state['context']}

Answer:
{state['answer']}

Return exactly one of these:
SUPPORTED
NOT SUPPORTED
"""

    response = llm.invoke(validation_prompt)

    result = response.content.strip().upper()

    is_valid = result.startswith("SUPPORTED")

    retry_count = state.get("retry_count", 0)

    if not is_valid:
        retry_count += 1

    print("Validation:", result)
    print("Retry count:", retry_count)

    return {
        "is_valid": is_valid,
        "validation_result": result,
        "retry_count": retry_count,
        "retry_feedback": (
            "Your previous answer was not supported. "
            "Use only facts explicitly available in the context."
            if not is_valid else ""
        )
    }
