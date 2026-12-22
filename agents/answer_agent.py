
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are an intelligent document assistant.

Answer using only the provided context.

If information is missing, say so clearly.

Context:
{context}

Question:
{question}

Validation feedback:
{retry_feedback}

Generate an accurate answer:
""")

def answer_agent(state):

    print("\n[Answer Agent] Generating answer...")

    chain = prompt | llm

    response = chain.invoke({
        "context": state["context"],
        "question": state["question"],
        "retry_feedback": state.get("retry_feedback", "")
    })

    return {
        "answer": response.content
    }
