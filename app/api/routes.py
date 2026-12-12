from fastapi import APIRouter, HTTPException

from app.schemas.request_schema import (
    BusinessRequest,
    SavedRequest
)

from app.services.request_processor import process_request

from app.database.crud import (
    save_request,
    get_request_by_id,
    get_all_requests
)

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AI Business Request Management API is running"
    }


@router.post(
    "/requests",
    response_model=SavedRequest
)
def create_request(request: BusinessRequest):

    try:
        # Step 1: Process the request using AI
        result = process_request(request.request_text)

        # Step 2: Save the processed request
        request_id = save_request(result)

        # Step 3: Retrieve the saved request
        saved_request = get_request_by_id(request_id)

        # Step 4: Return the complete response
        return saved_request

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Request processing failed."
        )


@router.get(
    "/requests",
    response_model = list[SavedRequest],
    summary ='Retrive all business requests',
    description = 'Retrieve all previously processed and stored business requests.'
)

def retrieve_all_requests():
    return get_all_requests()

@router.get(
    "/requests/{request_id}",
    response_model= SavedRequest,
    summary ="Retrieve a business request by ID",
    description = "Retrieve a previously processed business request using its unique request ID.",
    responses = {
        404:{
            "description": "Business request not found",
            "content": {
                "application/json":{
                    "example":{
                        "detail":"Business request not found."
                    }
                }
            }
        }
    }
)

def retrieve_request(request_id : int):

    result = get_request_by_id(request_id)

    if result is None:
        raise HTTPException(
            status_code = 404,
            detail = "Business request not found."
        )

    return result
