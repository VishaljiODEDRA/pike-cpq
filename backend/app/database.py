import os
import sys
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


def get_data_directory() -> Path:
    """Return the appropriate writable data directory."""

    # Development, Docker and Render.
    if not getattr(sys, "frozen", False):
        return (
            Path(__file__).resolve().parents[1]
            / "data"
        )

    # Packaged Windows application.
    if sys.platform == "win32":
        local_app_data = os.getenv("LOCALAPPDATA")

        if local_app_data:
            return Path(local_app_data) / "PikeCPQ"

        return (
            Path.home()
            / "AppData"
            / "Local"
            / "PikeCPQ"
        )

    # Packaged macOS application.
    if sys.platform == "darwin":
        return (
            Path.home()
            / "Library"
            / "Application Support"
            / "PikeCPQ"
        )

    # Packaged Linux application.
    return (
        Path.home()
        / ".local"
        / "share"
        / "PikeCPQ"
    )


DATA_DIR = get_data_directory()

DATA_DIR.mkdir(
    parents=True,
    exist_ok=True
)

DATABASE_FILE = DATA_DIR / "pike.db"

DEFAULT_DATABASE_URL = (
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

if getattr(sys, "frozen", False):
    DATABASE_URL = DEFAULT_DATABASE_URL
else:
    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        DEFAULT_DATABASE_URL
    )

if DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://",
        "postgresql+psycopg://",
        1
    )
elif DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://",
        "postgresql+psycopg://",
        1
    )

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args=(
        {"check_same_thread": False}
        if DATABASE_URL.startswith("sqlite")
        else {}
    )
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()