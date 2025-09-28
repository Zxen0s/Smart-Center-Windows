@echo off
title Smart Center Windows - Build Tool

REM Set console window size to very small
mode con cols=40 lines=10
cls

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Run the build script
python build.py

echo.
echo Press any key to exit...
pause >nul
