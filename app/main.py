from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import DEFAULT_DB_PATH, init_db
from app.routes import router
from app.triage_service import TriageService


def create_app(db_path=DEFAULT_DB_PATH):
    @asynccontextmanager
    async def lifespan(application: FastAPI):
        init_db(application.state.db_path)
        yield

    application = FastAPI(
        title="Mini Help Desk",
        description="REST API for technical support tickets",
        version="1.0.0",
        lifespan=lifespan,
    )

    application.state.db_path = db_path
    application.state.triage_service = TriageService()

    @application.get("/health")
    def health():
        return {"status": "ok"}

    application.include_router(router)

    return application


app = create_app()
