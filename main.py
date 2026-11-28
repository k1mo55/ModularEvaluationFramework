from src.embeddings.factory import create_embedding_model

embedding_model = create_embedding_model(
    model_name="BAAI/bge-small-en-v1.5",
    query_prefix="Represent this sentence for searching relevant passages: "
)

vectors = embedding_model.embed_documents([
    "Capital expenditure increased in 2018.",
    "The company reported higher revenue."
])

query_vector = embedding_model.embed_query(
    "What was the capital expenditure?"
)

print("Number of vectors:", len(vectors))
print("Document dimension:", len(vectors[0]))
print("Query dimension:", len(query_vector))