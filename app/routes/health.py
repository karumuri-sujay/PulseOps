from fastapi import APIRouter

router = APIRouter()


@router.get("/health", summary="Liveness check")
def health():
    """Returns 200 if the service is running."""
    return {"status": "ok"}


@router.get("/ready", summary="Readiness check")
def ready():
    """Returns 200 if the service is ready to accept traffic."""
    return {"status": "ready"}
