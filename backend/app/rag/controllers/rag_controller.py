from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile
)

from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from app.database.database import get_db

from app.repositories.media_repository import MediaRepository

from app.rag.schemas.rag_schema import ChatRequest

from app.rag.repositories.document_repository import DocumentRepository
from app.rag.repositories.vector_repository import VectorRepository
from app.rag.repositories.conversation_repository import ConversationRepository

from app.rag.services.document_ingestion_service import DocumentIngestionService
from app.rag.services.embedding_service import EmbeddingService
from app.rag.services.retrieval_service import RetrievalService
from app.rag.services.rag_service import RAGService

from app.rag.dependencies import (
    get_embedding_service,
    get_vector_repository,
    get_llm_client
)

from app.rag.adapters.ollama_adapter import OllamaAdapter
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/rag",
    tags=["RAG Chatbot"]
)


@router.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    media_repository = MediaRepository()

    try:

        # Save original file
        file_path = await media_repository.save(file)

        # Process document outside the async event loop
        ingestion_service = DocumentIngestionService(db)

        result = await run_in_threadpool(
            ingestion_service.ingest,
            str(file_path),
            file.filename
        )

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        logger.exception("Document ingestion failed")

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    try:

        embedding_service = get_embedding_service()

        vector_repository = get_vector_repository()

        document_repository = DocumentRepository(db)

        conversation_repository = ConversationRepository(db)

        retrieval_service = RetrievalService(
            embedding_service,
            vector_repository,
            document_repository
        )

        llm_client = get_llm_client()

        rag_service = RAGService(
            retrieval_service,
            llm_client,
            conversation_repository
        )

        return rag_service.chat(
            question=request.question,
            conversation_id=request.conversation_id,
            document_ids=request.document_ids
        )

    except ValueError as error:

        logger.exception("RAG validation error")

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        logger.exception("RAG chat request failed")

        raise HTTPException(
            status_code=502,
            detail="RAG chat generation failed"
        )


@router.get("/documents")
def list_documents(
    db: Session = Depends(get_db)
):

    repository = DocumentRepository(db)

    documents = repository.get_all()

    return [
        {
            "id": document.id,
            "name": document.name,
            "status": document.status,
            "created_at": document.created_at
        }
        for document in documents
    ]


@router.get("/conversations/{conversation_id}")
def get_conversation(
    conversation_id: str,
    db: Session = Depends(get_db)
):

    repository = ConversationRepository(db)

    conversation = repository.get_conversation(
        conversation_id
    )

    if not conversation:

        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    messages = repository.get_history(
        conversation_id,
        limit=100
    )

    return {
        "conversation_id": conversation_id,
        "messages": [
            {
                "id": message.id,
                "role": message.role,
                "content": message.content,
                "sources": message.sources,
                "created_at": message.created_at
            }
            for message in messages
        ]
    }