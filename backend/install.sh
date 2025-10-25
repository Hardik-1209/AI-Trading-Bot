#!/bin/bash

echo "Installing Trading Bot Dependencies..."
echo

echo "Installing Python packages..."
pip install -r requirements.txt

echo
echo "Creating .env file template..."
if [ ! -f .env ]; then
    cat > .env << EOF
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-70b-8192
EOF
    echo ".env file created. Please edit it with your Groq API key."
else
    echo ".env file already exists."
fi

echo
echo "Running setup test..."
python test_setup.py

echo
echo "Setup complete!"
echo "To start the server, run: python app.py" 