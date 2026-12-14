from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.controllers.task_controller import router
from app.database.database import Base, engine

from app.rag.controllers.rag_controller import router as rag_router
from app.rag.models.document import Document, DocumentChunk
from app.rag.models.conversation import Conversation, ChatMessage


from app.repositories.run_repository import Run


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title="AI Hub API",
    description="Backend API for the AI Hub application",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router)
app.include_router(rag_router)


@app.get("/")
def home():

    return {
        "message": "Welcome to the AI Hub API",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }