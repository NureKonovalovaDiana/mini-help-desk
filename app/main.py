import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import DEFAULT_DB_PATH, init_db
from app.routes import router
from app.triage_agent import AgentTriageService
from app.triage_provider import DemoMockLLM
from app.triage_service import TriageService


def create_app(
    db_path=DEFAULT_DB_PATH,
    triage_mode="disabled",
):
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
    application.state.triage_mode = triage_mode

    if triage_mode == "disabled":
        application.state.triage_service = TriageService()

    elif triage_mode == "mock":
        application.state.triage_service = TriageService(
            provider=DemoMockLLM(),
            enabled=True,
        )

    elif triage_mode == "agent":
        application.state.triage_service = AgentTriageService(
            provider=DemoMockLLM(agent=True),
            enabled=True,
        )

    else:
        raise ValueError(
            f"Unsupported triage mode: {triage_mode}"
        )

    @application.get("/health")
    def health():
        return {"status": "ok"}

    application.include_router(router)

    return application


app = create_app(
    triage_mode=os.getenv("TRIAGE_MODE", "disabled")
)
