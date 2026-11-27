
from fastapi import FastAPI
from app.routers.users import router as users_router
from app.routers.projects import router as projects_router
from app.routers.tasks import router as tasks_router
from app.routers.comments import router as comments_router
from app.routers import comments
from app.routers import labels
from sqlalchemy import text
from app.database import engine
from fastapi import FastAPI, HTTPException
app = FastAPI(
    title="TaskFlow API",
    description="REST API для управления задачами команды",
    version="1.0.0",
)

app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)
app.include_router(comments_router)
app.include_router(labels.router)



@app.get("/")
def read_root():
    return {"message": "TaskFlow API is running"}


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "ok",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )


