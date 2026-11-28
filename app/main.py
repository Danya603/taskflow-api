import logging
import os

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.database import engine
from app.routers import labels
from app.routers.comments import router as comments_router
from app.routers.projects import router as projects_router
from app.routers.tasks import router as tasks_router
from app.routers.users import router as users_router

# Настройка логирования через переменную окружения
log_level = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=getattr(logging, log_level, logging.INFO),
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="TaskFlow API",
    description="REST API для управления задачами команды",
    version="1.0.0",
)


@app.exception_handler(IntegrityError)
async def integrity_error_handler(
    request: Request,
    exc: IntegrityError,
):
    logger.warning(
        "Database constraint violation: %s %s",
        request.method,
        request.url.path,
    )

    return JSONResponse(
        status_code=409,
        content={
            "detail": "Conflict: duplicate value or database constraint violation"
        },
    )


app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)
app.include_router(comments_router)
app.include_router(labels.router)


@app.get("/")
def read_root():
    logger.debug("Root endpoint requested")
    return {"message": "TaskFlow API is running"}


@app.get("/health")
def health_check():
    logger.debug("Checking database connection")

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        logger.info("Database connection is healthy")

        return {"status": "ok", "database": "connected"}

    except SQLAlchemyError:
        logger.exception("Database connection failed")

        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )


@app.get("/logs-demo")
def logs_demo():
    logger.debug("This is a DEBUG message")
    logger.info("This is an INFO message")
    logger.warning("This is a WARNING message")
    logger.error("This is an ERROR message")
    logger.critical("This is a CRITICAL message")

    return {"message": "All logging levels have been demonstrated"}
