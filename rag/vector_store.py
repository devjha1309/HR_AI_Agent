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

        self.collection.upsert(
            ids=[doc_id],
            embeddings=[embedding],
            documents=[document],
            metadatas=[metadata]
        )

    def list_filenames(self):
        """Return the distinct source filenames currently indexed."""
        records = self.collection.get(include=["metadatas"])
        return sorted(
            {
                metadata["filename"]
                for metadata in records.get("metadatas", [])
                if metadata and metadata.get("filename")
            }
        )

    def remove_document(self, filename):
        """Remove all indexed chunks for a source document before re-indexing it."""
        records = self.collection.get(where={"filename": filename})
        ids = records.get("ids", [])
        if ids:
            self.collection.delete(ids=ids)

    def search(self, embedding, top_k=3):

        return self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k
        )
