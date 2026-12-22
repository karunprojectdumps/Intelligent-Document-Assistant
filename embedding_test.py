from sentence_transformers import SentenceTransformer

# Load local embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

text = "RAG combines retrieval with generation."

# Generate embedding
embedding = model.encode(text)

print("Embedding generated successfully!")
print("Dimensions:", embedding.shape)
print(embedding)