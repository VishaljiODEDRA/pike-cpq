@echo off
setlocal

cd /d "%~dp0.."

echo ========================================
echo               PikeCPQ
echo      Smart Textile Quotation System
echo ========================================
echo.

where docker >nul 2>&1

if errorlevel 1 (
    echo ERROR: Docker is not installed.
    echo Please install Docker Desktop.
    pause
    exit /b 1
)

docker compose version >nul 2>&1

if errorlevel 1 (
    echo ERROR: Docker Compose is unavailable.
    echo Please install Docker Compose.
    pause
    exit /b 1
)

docker info >nul 2>&1

if errorlevel 1 (
    echo ERROR: Docker is not running.
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)

echo Docker is available.
echo.
echo Starting PikeCPQ...
echo.
echo Application: http://127.0.0.1:8000
echo API documentation: http://127.0.0.1:8000/docs
echo.
echo The first build may take several minutes.
echo Press Control+C to stop the application.
echo.

docker compose up --build

set "RESULT=%ERRORLEVEL%"

echo.
echo PikeCPQ has stopped.
pause

exit /b %RESULT%