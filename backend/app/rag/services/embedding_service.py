from sentence_transformers import SentenceTransformer

from app.core.config_registry import ConfigRegistry


class EmbeddingService:

    def __init__(self):

        config = ConfigRegistry.access()

        self.model = SentenceTransformer(
            config.embedding_model
        )


    def embed_documents(self, texts: list[str]):

        embeddings = self.model.encode(
            texts,
            batch_size=32,
            normalize_embeddings=True,
            convert_to_numpy=True
        )

        return embeddings


    def embed_query(self, question: str):

        query = (
            "Represent this sentence for searching "
            "relevant passages: " + question
        )

        embedding = self.model.encode(
            query,
            normalize_embeddings=True,
            convert_to_numpy=True
        )

        return embedding.tolist()