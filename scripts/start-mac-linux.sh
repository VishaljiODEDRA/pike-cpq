#!/usr/bin/env bash

set -euo pipefail

# Navigate to the project root.
cd "$(dirname "$0")/.."

echo "========================================"
echo "             PikeCPQ"
echo "    Smart Textile Quotation System"
echo "========================================"
echo

# Verify Docker is installed.
if ! command -v docker >/dev/null 2>&1; then
    echo "ERROR: Docker is not installed."
    echo "Please install Docker Desktop or Docker Engine."
    exit 1
fi

# Verify Docker Compose is available.
if ! docker compose version >/dev/null 2>&1; then
    echo "ERROR: Docker Compose is unavailable."
    echo "Please install Docker Compose."
    exit 1
fi

# Verify Docker is running.
if ! docker info >/dev/null 2>&1; then
    echo "ERROR: Docker is not running."
    echo "Please start Docker and try again."
    exit 1
fi

echo "Docker is available."
echo
echo "Starting PikeCPQ..."
echo
echo "Application: http://127.0.0.1:8000"
echo "API documentation: http://127.0.0.1:8000/docs"
echo
echo "The first build may take several minutes."
echo "Press Control+C to stop the application."
echo

docker compose up --build