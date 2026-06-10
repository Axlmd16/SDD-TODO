from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI

from database import init_db
from routers.tareas import tareas_router


def create_app(db_path: Optional[str] = None) -> FastAPI:
    if db_path is None:
        db_path = "tareas.db"

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        import routers.tareas

        routers.tareas.DB_PATH = db_path
        init_db(db_path)
        yield

    app = FastAPI(
        title="API de Tareas",
        description="API para gestionar tareas pendientes",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.include_router(tareas_router)

    @app.get(
        "/health",
        summary="Health check",
        description="Estado de la API",
    )
    def health():
        return {"status": "ok", "version": "1.0.0"}

    return app


app = create_app()
