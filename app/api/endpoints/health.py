from fastapi import APIRouter

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("/")
async def health_check():
    """
    Health check endpoint.

    Returns the current status of the SIMADE-Core API.
    """
    return {
        "status": "healthy",
        "service": "SIMADE-Core",
        "version": "0.1.0",
        "message": "SIMADE-Core API is running successfully."
    }

