from fastapi import FastAPI

from app.database import DEFAULT_DB_PATH, init_db


def create_app(db_path=DEFAULT_DB_PATH):
    init_db(db_path)

    application = FastAPI(
        title="Mini Help Desk",
        description="REST API for technical support tickets",
        version="1.0.0",
    )

    application.state.db_path = db_path

    @application.get("/health")
    def health():
        return {"status": "ok"}

    return application


app = create_app()
