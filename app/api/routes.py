from fastapi import APIRouter, HTTPException

from app.schemas.request_schema import(
    BusinessRequest,
    ProcessedRequest
)

from app.services.request_processor import process_request

router = APIRouter()

@router.get("/health")
def health_check():
    return{
        "status" : "healthy",
        "message" : "AI Business Request Management API is running"
        
    }
    
@router.post(
    "/requests",
    response_model = ProcessedRequest
)

def create_request(request: BusinessRequest):
    try:
        result = process_request(request.request_text)
        return result
    
    except ValueError as error:
        raise HTTPException(
            status_code = 400,
            detail = str(error)
        )
        
    except Exception as error:
        raise HTTPException(
            status_code = 500,
            detail = "Request processing failed."
        )