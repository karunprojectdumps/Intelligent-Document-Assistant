
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from rag.document_loader import load_documents, split_documents

def create_vector_store():

    print("Loading PDF documents...")

    documents = load_documents()

    print("Splitting documents...")

    chunks = split_documents(documents)

    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Creating FAISS vector database...")

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local("vector_db")

    print("Vector database created successfully!")

    return db


if __name__ == "__main__":
    create_vector_store()
