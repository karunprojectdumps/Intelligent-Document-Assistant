
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Project documents folder
DOCUMENTS_PATH = Path("documents")

def load_documents():
    documents = []

    for pdf_file in DOCUMENTS_PATH.glob("*.pdf"):
        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        pages = loader.load()

        documents.extend(pages)

    print(f"\nTotal pages loaded: {len(documents)}")
    return documents


def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Total chunks created: {len(chunks)}")
    return chunks


if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)

    for i, chunk in enumerate(chunks[:3]):
        print(f"\nChunk {i + 1}:")
        print(chunk.page_content[:300])
