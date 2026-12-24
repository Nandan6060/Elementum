@echo off
title Elementum - Chapter 1
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
    py main.py
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        python main.py
    ) else (
        echo Python 3 was not found. Please install Python 3 from https://www.python.org/
    )
)

echo.
pause