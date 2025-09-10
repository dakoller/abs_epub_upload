#!/bin/bash
# Development script to run the EPUB Upload & Validator Microservice

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -e .

# Create ebooks directory if it doesn't exist
mkdir -p ebooks
mkdir -p ebooks/.incoming

# Run the application
echo "Starting the application..."
python main.py
