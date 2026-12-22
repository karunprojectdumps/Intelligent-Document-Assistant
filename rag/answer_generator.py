
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from rag.retriever import load_vector_store

# Initialize local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Create prompt template
prompt = ChatPromptTemplate.from_template("""
You are an intelligent document assistant.

Answer the user's question using ONLY the
provided context.

If the answer is not available in the context,
say: "I couldn't find this information
in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
""")

def generate_answer(question):

    # Load FAISS database
    db = load_vector_store()

    # Retrieve relevant document chunks
    results = db.similarity_search(question, k=3)

    # Prepare context
    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    # Generate answer
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    print("\nAI Generated Answer:\n")
    print(response.content)

    print("\nSources:")

    for doc in results:
        print(
            doc.metadata.get("source"),
            "Page:",
            doc.metadata.get("page")
        )


if __name__ == "__main__":

    question = input("Ask your document assistant: ")

    generate_answer(question)
