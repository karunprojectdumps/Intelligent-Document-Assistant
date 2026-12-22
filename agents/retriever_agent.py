
from rag.retriever import load_vector_store

def retriever_agent(state):

    question = state["question"]

    print("\n[Retriever Agent] Searching documents...")

    db = load_vector_store()

    results = db.similarity_search(question, k=3)

    context = "\n\n".join(
        doc.page_content for doc in results
    )

    sources = [
        {
            "source": doc.metadata.get("source"),
            "page": doc.metadata.get("page")
        }
        for doc in results
    ]

    return {
        "context": context,
        "sources": sources
    }
