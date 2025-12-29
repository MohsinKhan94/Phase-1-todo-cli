@echo off
if "%1"=="interactive" (
    python src/main.py interactive
) else (
    python src/main.py %*
)