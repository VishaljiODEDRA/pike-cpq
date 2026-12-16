import argparse
import sys
import threading
import time
import webbrowser
from multiprocessing import freeze_support

import uvicorn

from app.database import DATA_DIR
from app.main import FRONTEND_DIST, app
from app.repositories.config_repository import (
    get_configuration,
)

HOST = "127.0.0.1"
PORT = 8765

APPLICATION_URL = f"http://{HOST}:{PORT}"


def validate_resources() -> None:
    """Verify that all packaged resources are available."""

    index_file = FRONTEND_DIST / "index.html"

    if not index_file.is_file():
        raise FileNotFoundError(
            f"Frontend is missing: {index_file}"
        )

    configuration = get_configuration()

    if not configuration["materials"]["materials"]:
        raise ValueError(
            "The material catalogue is empty."
        )


def open_browser_when_ready(
    server: uvicorn.Server,
) -> None:
    """Open the browser after FastAPI has started."""

    for _ in range(300):

        if server.started:
            webbrowser.open(
                f"{APPLICATION_URL}/?mode=shared"
            )
            return

        if server.should_exit:
            return

        time.sleep(0.1)

    print(
        "Browser did not open automatically. "
        f"Open {APPLICATION_URL} manually."
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="PikeCPQ standalone application"
    )

    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Start without opening a browser."
    )

    args = parser.parse_args()

    print("=" * 55)
    print("PikeCPQ")
    print("Smart Textile Quotation System")
    print("=" * 55)

    try:
        validate_resources()

        print("Configuration loaded successfully.")
        print(f"Application: {APPLICATION_URL}")
        print(f"API documentation: {APPLICATION_URL}/docs")
        print(f"Data directory: {DATA_DIR}")
        print()
        print("Keep this window open while using PikeCPQ.")
        print("Press Control+C to stop the application.")
        print()

        config = uvicorn.Config(
            app=app,
            host=HOST,
            port=PORT,
            loop="asyncio",
            http="h11",
            ws="none",
            reload=False,
            log_level="info",
        )

        server = uvicorn.Server(config)

        if not args.no_browser:
            threading.Thread(
                target=open_browser_when_ready,
                args=(server,),
                daemon=True,
            ).start()

        server.run()

        if not server.started:
            print("PikeCPQ could not start.")
            return 1

        return 0

    except Exception as error:
        print()
        print("PikeCPQ failed to start.")
        print(str(error))
        return 1


if __name__ == "__main__":
    freeze_support()
    sys.exit(main())