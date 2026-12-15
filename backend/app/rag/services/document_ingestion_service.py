from app.rag.services.document_processing_service import (
    DocumentProcessingService
)

from app.rag.services.chunking_service import (
    ChunkingService
)

from app.rag.services.embedding_service import (
    EmbeddingService
)

from app.rag.repositories.document_repository import (
    DocumentRepository
)

from app.rag.repositories.vector_repository import (
    VectorRepository
)


class DocumentIngestionService:

    def __init__(self, db):

        self.document_repository = DocumentRepository(db)

        self.document_processor = DocumentProcessingService()

        self.chunking_service = ChunkingService()

        self.embedding_service = EmbeddingService()

        self.vector_repository = VectorRepository()


    def ingest(self, file_path: str, filename: str):

        document = self.document_repository.create_document(
            name=filename,
            file_path=file_path
        )

        try:

            # 1. Extract document text
            pages = self.document_processor.extract_text(
                file_path
            )

            if not pages:
                raise ValueError("No readable text found")

            # 2. Split extracted text into chunks
            chunks = self.chunking_service.create_chunks(
                pages
            )

            print("Total pages:", len(pages))
            print("Total chunks generated:", len(chunks))

            for chunk in chunks:
                print("Chunk:", chunk["chunk_index"])
                print("Content length:", len(chunk["text"]))

            if not chunks:
                raise ValueError("No chunks generated")

            # 3. Generate embeddings
            texts = [
                chunk["text"]
                for chunk in chunks
            ]

            embeddings = self.embedding_service.embed_documents(
                texts
            )

            # 4. Assign unique IDs to chunks
            from uuid import uuid4

            for chunk in chunks:
                chunk["id"] = str(uuid4())

            # 5. Store chunk text in PostgreSQL
            self.document_repository.save_chunks(
                document.id,
                chunks
            )

            # 6. Store embeddings in Qdrant
            self.vector_repository.add_chunks(
                chunks,
                embeddings,
                document.id
            )

            # 7. Update document status
            self.document_repository.update_status(
                document,
                "indexed"
            )

            return {
                "document_id": document.id,
                "filename": filename,
                "chunk_count": len(chunks),
                "status": "indexed"
            }

        except Exception:

            self.document_repository.update_status(
                document,
                "failed"
            )

            raise