import re


class ChunkingService:

    def __init__(self, chunk_size=100, overlap=20):

        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError("Invalid chunk overlap")

        self.chunk_size = chunk_size
        self.overlap = overlap


    def create_chunks(self, pages: list[dict]) -> list[dict]:

        chunks = []

        chunk_index = 0

        for page in pages:

            text = re.sub(
                r"\s+",
                " ",
                page["text"]
            ).strip()

            words = text.split()

            start = 0

            while start < len(words):

                end = min(
                    start + self.chunk_size,
                    len(words)
                )

                chunk_text = " ".join(
                    words[start:end]
                )

                chunks.append({
                    "chunk_index": chunk_index,
                    "page_number": page["page_number"],
                    "text": chunk_text
                })

                chunk_index += 1

                if end == len(words):
                    break

                start = end - self.overlap

        return chunks