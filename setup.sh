#!/bin/bash

# URL Shortener Setup Script

echo "=== URL Shortener Setup Script ==="
echo "This script will help you set up the URL Shortener application."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3 and try again."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "\nCreating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment."
        exit 1
    fi
fi

# Activate virtual environment
echo "\nActivating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install dependencies
echo "\nInstalling dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "\nCreating .env file..."
    cp .env.example .env
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create .env file."
        exit 1
    fi
fi

# Run MySQL setup script
echo "\nSetting up MySQL database..."
python setup_mysql.py
if [ $? -ne 0 ]; then
    echo "Error: Failed to set up MySQL database."
    exit 1
fi

echo "\n=== Setup Complete! ==="
echo "You can now run the application with: python manage.py runserver"
echo "Visit http://localhost:8000 in your browser to access the application."