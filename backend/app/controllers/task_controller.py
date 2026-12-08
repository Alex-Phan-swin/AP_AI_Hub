from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.repositories.run_repository import RunRepository
from app.repositories.media_repository import MediaRepository
from app.factories.model_router import ModelRouter
from app.presenters.response_presenter import ResponsePresenter
from app.schemas.execution_schema import MathRequest


router = APIRouter(prefix="/api/runs", tags=["AI Executions"])


class TaskController:

    def __init__(self):

        self.model_router = ModelRouter()
        self.presenter = ResponsePresenter()
        self.media_repository = MediaRepository()


    async def process_math(self, request, db: Session):

        repository = RunRepository(db)

        run = repository.create(
            domain="general",
            tool="math",
            input_data=request.expression
        )

        try:

            strategy = self.model_router.create_execution("math")

            result = await strategy.execute({
                "expression": request.expression
            })

            repository.update(
                run,
                output_data=str(result),
                status="completed"
            )

            return self.presenter.format(
                run.id,
                "general",
                "math",
                result
            )

        except Exception as error:

            repository.update(
                run,
                output_data=str(error),
                status="failed"
            )

            raise HTTPException(
                status_code=400,
                detail="Mathematical execution failed"
            )


    async def process_vision(
        self,
        prompt: str,
        image: UploadFile,
        db: Session
    ):

        repository = RunRepository(db)

        image_path = await self.media_repository.save(image)

        run = repository.create(
            domain="vision",
            tool="image_analysis",
            input_data=f"Image: {image_path.name}; Prompt: {prompt}"
        )

        try:

            strategy = self.model_router.create_execution("vision")

            result = await strategy.execute({
                "image_path": str(image_path),
                "prompt": prompt
            })

            repository.update(
                run,
                output_data=str(result),
                status="completed"
            )

            return self.presenter.format(
                run.id,
                "vision",
                "image_analysis",
                result
            )

        except Exception:

            repository.update(
                run,
                output_data="Vision analysis failed",
                status="failed"
            )

            raise HTTPException(
                status_code=502,
                detail="Vision model execution failed"
            )


controller = TaskController()


@router.post("/math")
async def execute_math(
    request: MathRequest,
    db: Session = Depends(get_db)
):

    return await controller.process_math(request, db)


@router.post("/vision")
async def execute_vision(
    prompt: str = Form("Describe the image."),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    return await controller.process_vision(
        prompt,
        image,
        db
    )

@router.get("/")
def get_execution_history(
    db: Session = Depends(get_db)
):

    repository = RunRepository(db)

    runs = repository.get_all()

    return [
        {
            "id": run.id,
            "domain": run.domain,
            "tool": run.tool,
            "status": run.status,
            "created_at": run.created_at
        }
        for run in runs
    ]