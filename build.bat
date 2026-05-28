@echo off
REM Build script for Windows

if "%1"=="install" (
    pip install -r requirements.txt
) else if "%1"=="dev" (
    pip install -e .
) else if "%1"=="build" (
    pip install build
    python -m build
) else if "%1"=="exe" (
    pip install PyInstaller
    python build_executable.py
) else if "%1"=="run" (
    python main.py
) else (
    echo PyQt6 Contact Manager - Build Script
    echo build.bat install  - Install dependencies
    echo build.bat dev      - Install in dev mode
    echo build.bat build    - Build distribution
    echo build.bat exe      - Build executable
    echo build.bat run      - Run application
)
