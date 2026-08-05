from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore


class Retriever:

    def __init__(self):
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def search(self, question, top_k=3):

        embedding = self.embedding_model.embed_text(question)

        results = self.vector_store.search(
            embedding,
            top_k=top_k
        )

        return results