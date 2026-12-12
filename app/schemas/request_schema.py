from pydantic import BaseModel, Field


class BusinessRequest(BaseModel):
    request_text: str = Field(
        ...,
        min_length=5,
        description="The employee's business request"
    )


class ClassificationResult(BaseModel):
    category: str
    priority: str
    department: str
    expected_action: str


class ProcessedRequest(BaseModel):
    original_request: str
    summary: str
    classification: ClassificationResult


class SavedRequest(ProcessedRequest):
    request_id: int
    status : str
    created_at: str
