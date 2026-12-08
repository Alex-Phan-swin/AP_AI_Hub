from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.controllers.task_controller import router
from app.database.database import Base, engine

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


app.include_router(router)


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