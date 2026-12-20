
from fastapi import FastAPI
from sqlalchemy import text

from app.db.database import engine
from app.api.tasks import router as tasks_router


app = FastAPI(
    title="Todo API",
    description="A Task Management API built with FastAPI",
    version="1.0.0",
)


app.include_router(tasks_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Todo API!",
        "status": "running",
    }


@app.get("/health")
async def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e),
        }
