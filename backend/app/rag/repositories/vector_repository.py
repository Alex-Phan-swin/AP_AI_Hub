from uuid import uuid4

from qdrant_client import QdrantClient, models

from app.core.config_registry import ConfigRegistry


class VectorRepository:

    def __init__(self):

        config = ConfigRegistry.access()

        self.client = QdrantClient(
            url=config.qdrant_url
        )

        self.collection = config.qdrant_collection

        self.dimension = config.embedding_dimension

        self._create_collection()


    def _create_collection(self):

        collections = self.client.get_collections()

        exists = any(
            collection.name == self.collection
            for collection in collections.collections
        )

        if not exists:

            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=models.VectorParams(
                    size=self.dimension,
                    distance=models.Distance.COSINE
                )
            )


    def add_chunks(
        self,
        chunks: list[dict],
        embeddings,
        document_id: str
    ):

        points = []

        for chunk, embedding in zip(chunks, embeddings):

            chunk_id = chunk["id"]

            points.append(
                models.PointStruct(
                    id=chunk_id,
                    vector=embedding.tolist(),
                    payload={
                        "document_id": document_id,
                        "chunk_id": chunk_id,
                        "page_number": chunk["page_number"],
                        "chunk_index": chunk["chunk_index"]
                    }
                )
            )

        if points:

            self.client.upsert(
                collection_name=self.collection,
                points=points
            )


    def delete_document(self, document_id: str):

        self.client.delete(
            collection_name=self.collection,
            points_selector=models.FilterSelector(
                filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="document_id",
                            match=models.MatchValue(
                                value=document_id
                            )
                        )
                    ]
                )
            )
        )

    def search(self, query_embedding, limit=5, document_ids=None):

        query_filter = None

        if document_ids:
            query_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key="document_id",
                        match=models.MatchAny(any=document_ids)
                    )
                ]
            )

        results = self.client.query_points(
            collection_name=self.collection,
            query=query_embedding,
            query_filter=query_filter,
            limit=limit,
            with_payload=True
        )

        return results.points