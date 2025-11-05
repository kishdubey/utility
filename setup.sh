#!/bin/bash
# Setup script for Mac Utility Tools

set -e

echo "=========================================="
echo "Mac Utility Tools - Setup"
echo "=========================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.7 or higher from https://www.python.org/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "✓ Found Python $PYTHON_VERSION"

# Check if we're in the right directory
if [ ! -f "utility.py" ]; then
    echo "Error: setup.sh must be run from the utility directory"
    exit 1
fi

# Install dependencies
echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt

# Make utility.py executable
echo ""
echo "Making utility.py executable..."
chmod +x utility.py

# Test installation
echo ""
echo "Testing installation..."
python3 utility.py --version

echo ""
echo "=========================================="
echo "✓ Setup complete!"
echo "=========================================="
echo ""
echo "Quick start:"
echo "  PDF tools:     python3 utility.py pdf --help"
echo "  YouTube tools: python3 utility.py youtube --help"
echo ""
echo "Examples:"
echo "  python3 utility.py pdf combine file1.pdf file2.pdf -o merged.pdf"
echo "  python3 utility.py youtube video <url> --format mp3"
echo ""
echo "For full documentation, see README.md"
