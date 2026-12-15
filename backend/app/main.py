import sys
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.quotes import router
from app.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title="PikeCPQ API",
    description=(
        "Independent textile quotation "
        "recruitment assessment prototype."
    ),
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)


app.include_router(router)

if getattr(sys, "frozen", False):

    # PyInstaller bundled frontend.
    FRONTEND_DIST = (
        Path(__file__).resolve().parents[1]
        / "frontend"
        / "dist"
    )
else:
    # Development, Docker and Render.
    FRONTEND_DIST = (
        Path(__file__).resolve().parents[2]
        / "frontend"
        / "dist"
    )


if FRONTEND_DIST.exists():
    app.mount(
        "/",
        StaticFiles(
            directory=FRONTEND_DIST,
            html=True
        ),
        name="frontend"
    )

if FRONTEND_DIST.exists():
    app.mount(
        "/",
        StaticFiles(
            directory=FRONTEND_DIST,
            html=True
        ),
        name="frontend"
    )