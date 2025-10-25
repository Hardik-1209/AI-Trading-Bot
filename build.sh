#!/bin/bash

echo "🚀 Building Trading Bot Backend for Render..."

# Set Python version
export PYTHON_VERSION=3.11.7

# Install system dependencies
echo "📦 Installing system dependencies..."
apt-get update -qq
apt-get install -y -qq build-essential python3-dev

# Install Python packages
echo "🐍 Installing Python packages..."
pip install --upgrade pip
pip install -r requirements-render.txt

echo "✅ Build completed successfully!" 