#!/bin/bash

echo "🚀 Building Trading Bot for Render..."

# Check available Python versions
echo "📋 Available Python versions:"
python3.11 --version 2>/dev/null && echo "✅ Python 3.11 available" || echo "❌ Python 3.11 not available"
python3.10 --version 2>/dev/null && echo "✅ Python 3.10 available" || echo "❌ Python 3.10 not available"
python3.9 --version 2>/dev/null && echo "✅ Python 3.9 available" || echo "❌ Python 3.9 not available"

# Try to use Python 3.11, fallback to 3.10, then 3.9
PYTHON_CMD=""
if command -v python3.11 &> /dev/null; then
    PYTHON_CMD="python3.11"
    echo "🐍 Using Python 3.11"
elif command -v python3.10 &> /dev/null; then
    PYTHON_CMD="python3.10"
    echo "🐍 Using Python 3.10"
elif command -v python3.9 &> /dev/null; then
    PYTHON_CMD="python3.9"
    echo "🐍 Using Python 3.9"
else
    echo "❌ No compatible Python version found"
    exit 1
fi

# Upgrade pip and install build tools
echo "📦 Upgrading pip and build tools..."
$PYTHON_CMD -m pip install --upgrade pip setuptools wheel

# Install packages with pre-built wheels only
echo "📦 Installing packages (pre-built wheels only)..."
$PYTHON_CMD -m pip install --only-binary=all -r requirements-ultra-minimal.txt

echo "✅ Build completed successfully!" 