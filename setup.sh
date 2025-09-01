#!/bin/bash

echo "🚀 Setting up Deep Research Streamlit App..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✅ Python 3 detected"
echo

# Make setup.py executable
chmod +x setup.py

# Run the setup script
python3 setup.py

echo
echo "Setup completed!"
