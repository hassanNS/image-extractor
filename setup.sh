#!/bin/bash
# Image Extractor Setup Script for macOS/Linux
# This script sets up the Python virtual environment and installs dependencies

echo "========================================"
echo "Image Extractor - Setup"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    echo "  macOS: brew install python3"
    echo "  Linux: sudo apt-get install python3 python3-venv python3-pip"
    exit 1
fi

echo "Python found. Checking version..."
python3 --version
echo

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully."
fi
echo

# Activate virtual environment and install dependencies
echo "Installing dependencies..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

python -m pip install --upgrade pip
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo
echo "========================================"
echo "Setup completed successfully!"
echo "========================================"
echo
echo "You can now run the program:"
echo "  source venv/bin/activate"
echo "  python main.py --input data --output output --gridlines"
echo
