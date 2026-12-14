from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=4000
    )

    conversation_id: str | None = None

    document_ids: list[str] | None = None


class SourceResponse(BaseModel):

    document_id: str

    document_name: str

    chunk_id: str

    page_number: int | None

    score: float

    excerpt: str


class ChatResponse(BaseModel):

    conversation_id: str

    answer: str

    sources: list[SourceResponse]