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


def extract_pdf_text(pdf_path: Path) -> str:
    """Extract selectable text from a PDF, raising a clear error for empty files."""
    reader = PdfReader(pdf_path)
    text = "\n".join(
        page_text
        for page in reader.pages
        if (page_text := page.extract_text())
    )
    if not text.strip():
        raise ValueError("No readable text was found in this PDF.")
    return text


def index_document(pdf_path: Path, embedding_model=None, vector_db=None) -> int:
    """Embed a PDF and upsert all of its chunks into the HR collection."""
    text = extract_pdf_text(pdf_path)
    chunks = DocumentChunker().chunk_document(text)
    embedding_model = embedding_model or EmbeddingModel()
    vector_db = vector_db or VectorStore()
    vector_db.remove_document(pdf_path.name)

    for index, chunk in enumerate(chunks):
        vector_db.add_document(
            doc_id=f"{pdf_path.name}_{index}",
            embedding=embedding_model.embed_text(chunk),
            document=chunk,
            metadata={"filename": pdf_path.name, "chunk": index},
        )

    return len(chunks)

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

        print(f"\nProcessing: {doc['filename']}")
        chunks = chunker.chunk_document(doc["content"])
        for index, chunk in enumerate(chunks):
            vector_db.add_document(
                f"{doc['filename']}_{index}",
                embedding_model.embed_text(chunk),
                chunk,
                {"filename": doc["filename"], "chunk": index},
            )
        print(f"Stored {len(chunks)} chunks.")

    print("\n✅ All documents indexed successfully.")
