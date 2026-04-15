from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from routes.health import router as health_router
from routes.tasks import router as tasks_router

app = FastAPI(
    title="PulseOps API",
    description="Sample application for the PulseOps DevOps portfolio project",
    version="1.0.0",
)

app.include_router(health_router, tags=["Health"])
app.include_router(tasks_router, prefix="/tasks", tags=["Tasks"])

# Auto-instrument all routes and expose /metrics for Prometheus
Instrumentator().instrument(app).expose(app)
