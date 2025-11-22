@echo off
REM Image Extractor - Quick Run Script for Windows
REM This script runs the image extractor with default settings

echo ========================================
echo Image Extractor
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first to set up the environment.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the program with default settings (data folder as input)
echo Running image extractor...
echo Input: data folder
echo Output: output folder
echo Images per composite: 4
echo Gridlines: Enabled
echo.

python main.py --input data --output output --gridlines

echo.
echo ========================================
echo Processing complete!
echo ========================================
echo Check the 'output' folder for your composite images.
echo.
pause
