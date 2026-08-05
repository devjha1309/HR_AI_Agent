from rag.embeddings import EmbeddingModel

model = EmbeddingModel()

text = "Employees receive 18 days of annual leave."

embedding = model.embed_text(text)

print(f"Embedding Dimension: {len(embedding)}")

print(embedding[:10])