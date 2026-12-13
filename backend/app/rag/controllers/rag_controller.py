from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from app.database.database import get_db
from app.repositories.media_repository import MediaRepository

from app.rag.services.document_ingestion_service import (
    DocumentIngestionService
)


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

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Document ingestion failed"
        )