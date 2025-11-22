@echo off
REM Image Extractor - Custom Run Script for Windows
REM This script allows you to customize the settings

echo ========================================
echo Image Extractor - Custom Settings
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

REM Get user input
set /p INPUT_FOLDER="Enter input folder (default: data): " || set INPUT_FOLDER=data
set /p OUTPUT_FOLDER="Enter output folder (default: output): " || set OUTPUT_FOLDER=output
set /p IMAGES_PER="How many images per composite? (default: 4): " || set IMAGES_PER=4
set /p RESOLUTION="Max resolution per image in pixels? (default: 2000): " || set RESOLUTION=2000
set /p VERTICAL="Use vertical layout (2 columns)? (y/n, default: n): " || set VERTICAL=n
set /p GRIDLINES="Draw gridlines? (y/n, default: y): " || set GRIDLINES=y
set /p GRIDLINE_WIDTH="Gridline width in pixels? (default: 3): " || set GRIDLINE_WIDTH=3

echo.
echo Running with settings:
echo   Input folder: %INPUT_FOLDER%
echo   Output folder: %OUTPUT_FOLDER%
echo   Images per composite: %IMAGES_PER%
echo   Max resolution: %RESOLUTION%px
echo   Vertical layout: %VERTICAL%
echo   Gridlines: %GRIDLINES%
echo   Gridline width: %GRIDLINE_WIDTH%px
echo.

REM Build command with options
set CMD=python main.py --input %INPUT_FOLDER% --output %OUTPUT_FOLDER% --images-per-composite %IMAGES_PER% --max-resolution %RESOLUTION%

if /i "%VERTICAL%"=="y" set CMD=%CMD% --vertical
if /i "%GRIDLINES%"=="y" set CMD=%CMD% --gridlines --gridline-width %GRIDLINE_WIDTH%

%CMD%

echo.
echo ========================================
echo Processing complete!
echo ========================================
echo Check the '%OUTPUT_FOLDER%' folder for your composite images.
echo.
pause
