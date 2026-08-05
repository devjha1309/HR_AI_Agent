import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="vectordb"
        )

        self.collection = self.client.get_or_create_collection(
            name="hr_documents"
        )

    def add_document(self, doc_id, embedding, document, metadata):

        self.collection.add(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[document],
            metadatas=[metadata]
        )

    def search(self, embedding, top_k=3):

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )