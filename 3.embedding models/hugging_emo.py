from langchain_huggingface import HuggingFaceEmbeddings

# Initialize embedding model
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Generate embedding
result = embedding.embed_query(
    "Delhi is the capital of India"
)

# Print response
print(result)