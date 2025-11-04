from fastapi import FastAPI

from .db import Base, engine
from .routers import organizations, buildings, activities


def create_app() -> FastAPI:
    app = FastAPI(title="Organizations Directory API")

    Base.metadata.create_all(bind=engine)

    app.include_router(organizations.router)
    app.include_router(buildings.router)
    app.include_router(activities.router)

    return app


app = create_app()


