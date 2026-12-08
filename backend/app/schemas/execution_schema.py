from pydantic import BaseModel, Field


class MathRequest(BaseModel):

    expression: str = Field(
        min_length=1,
        max_length=500
    )


class VisionRequest(BaseModel):

    prompt: str = Field(
        default="Describe the image.",
        min_length=1,
        max_length=2000
    )


class ExecutionResponse(BaseModel):

    run_id: int

    domain: str

    tool: str

    status: str

    result: dict