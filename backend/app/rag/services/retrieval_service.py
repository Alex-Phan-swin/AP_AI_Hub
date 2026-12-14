from app.rag.services.embedding_service import EmbeddingService
from app.rag.repositories.vector_repository import VectorRepository
from app.rag.repositories.document_repository import DocumentRepository


class RetrievalService:

    def __init__(self, embedding_service, vector_repository, document_repository):

        self.embedding_service = embedding_service
        self.vector_repository = vector_repository
        self.document_repository = document_repository


    def retrieve(self, question: str, top_k=5, document_ids=None):

        # 1. Convert question into embedding
        query_embedding = self.embedding_service.embed_query(
            question
        )

        # 2. Search Qdrant
        results = self.vector_repository.search(
            query_embedding=query_embedding,
            limit=top_k,
            document_ids=document_ids
        )

        # 3. Extract matching chunk IDs
        chunk_ids = [
            str(point.payload["chunk_id"])
            for point in results
        ]

        # 4. Retrieve actual text from PostgreSQL
        chunks = self.document_repository.get_chunks_by_ids(
            chunk_ids
        )

        # 5. Match database chunks with similarity scores
        chunk_map = {
            chunk.id: chunk
            for chunk in chunks
        }

        retrieved = []

        for point in results:

            chunk_id = str(point.payload["chunk_id"])

            chunk = chunk_map.get(chunk_id)

            if chunk is None:
                continue

            retrieved.append({
                "chunk_id": chunk.id,
                "document_id": chunk.document_id,
                "content": chunk.content,
                "page_number": chunk.page_number,
                "score": float(point.score),
                "document_name": chunk.document.name
            })

        return retrieved