
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def load_vector_store():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        "vector_db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db


def search_documents(question):

    db = load_vector_store()

    results = db.similarity_search(
        question,
        k=3
    )

    print("\nRelevant information:\n")

    for i, result in enumerate(results):

        print(f"\nResult {i+1}:")
        print(result.page_content)

        print("Source:", result.metadata.get("source"))
        print("Page:", result.metadata.get("page"))


if __name__ == "__main__":

    question = input("Ask a question about your PDFs: ")

    search_documents(question)
