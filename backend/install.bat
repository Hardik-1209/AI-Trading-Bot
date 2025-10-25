@echo off
echo Installing Trading Bot Dependencies...
echo.

echo Installing Python packages...
pip install -r requirements.txt

echo.
echo Creating .env file template...
if not exist .env (
    echo # Groq API Configuration > .env
    echo GROQ_API_KEY=your_groq_api_key_here >> .env
    echo GROQ_MODEL=llama3-70b-8192 >> .env
    echo .env file created. Please edit it with your Groq API key.
) else (
    echo .env file already exists.
)

echo.
echo Running setup test...
python test_setup.py

echo.
echo Setup complete! 
echo To start the server, run: python app.py
pause 