from pathlib import Path
from pypdf import PdfReader
from rag.chunker import DocumentChunker
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore

class PDFLoader:

    def __init__(self, folder_path: str):
        self.folder_path = Path(folder_path)

    def load_documents(self):
        documents = []

        pdf_files = self.folder_path.glob("*.pdf")

        for pdf in pdf_files:

            reader = PdfReader(pdf)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            documents.append(
                {
                    "filename": pdf.name,
                    "content": text,
                }
            )

        return documents

if __name__ == "__main__":

    # Create loader
    loader = PDFLoader("documents")

    # Load PDFs
    docs = loader.load_documents()

    # Create chunker
    chunker = DocumentChunker()

    # Create embedding model
    embedding_model = EmbeddingModel()

    # Create vector database
    vector_db = VectorStore()

    # Process all documents
    for doc in docs:

        chunks = chunker.chunk_document(doc["content"])

        print(f"\nProcessing: {doc['filename']}")

        for index, chunk in enumerate(chunks):

            embedding = embedding_model.embed_text(chunk)

            vector_db.add_document(
                doc_id=f"{doc['filename']}_{index}",
                embedding=embedding,
                document=chunk,
                metadata={
                    "filename": doc["filename"],
                    "chunk": index,
                },
            )

        print(f"Stored {len(chunks)} chunks.")

    print("\n✅ All documents indexed successfully.")

    

if __name__ == "__main__":

    # Create loader
    loader = PDFLoader("documents")

    # Load all PDFs
    docs = loader.load_documents()

    # Create chunker
    chunker = DocumentChunker()

    # Chunk documents
    for doc in docs:

        chunks = chunker.chunk_document(doc["content"])

        print(f"Processing: {doc['filename']}")
        print(f"Stored {len(chunks)} chunks.")