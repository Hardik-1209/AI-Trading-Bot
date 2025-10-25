#!/usr/bin/env python3
"""
Test script to verify the trading bot setup
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing imports...")
    
    try:
        import flask
        print("✅ Flask imported successfully")
    except ImportError as e:
        print(f"❌ Flask import failed: {e}")
        return False
    
    try:
        import flask_cors
        print("✅ Flask-CORS imported successfully")
    except ImportError as e:
        print(f"❌ Flask-CORS import failed: {e}")
        return False
    
    try:
        import groq
        print("✅ Groq imported successfully")
    except ImportError as e:
        print(f"❌ Groq import failed: {e}")
        return False
    
    try:
        import ccxt
        print("✅ CCXT imported successfully")
    except ImportError as e:
        print(f"❌ CCXT import failed: {e}")
        return False
    
    try:
        import ta
        print("✅ TA-Lib imported successfully")
    except ImportError as e:
        print(f"❌ TA-Lib import failed: {e}")
        return False
    
    try:
        import pandas
        print("✅ Pandas imported successfully")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ Python-dotenv imported successfully")
    except ImportError as e:
        print(f"❌ Python-dotenv import failed: {e}")
        return False
    
    return True

def test_environment():
    """Test environment configuration"""
    print("\nTesting environment...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('GROQ_API_KEY')
    if api_key and api_key != 'your_groq_api_key_here':
        print("✅ Groq API key found")
        return True
    else:
        print("❌ Groq API key not found or not set")
        print("Please create a .env file with your Groq API key")
        return False

def test_bitget_connection():
    """Test Bitget connection"""
    print("\nTesting Bitget connection...")
    
    try:
        import ccxt
        exchange = ccxt.bitget()
        
        # Test fetching ticker
        ticker = exchange.fetch_ticker('SOL/USDT')
        print(f"✅ Bitget connection successful")
        print(f"   Current SOL/USDT price: ${ticker['last']:.4f}")
        return True
    except Exception as e:
        print(f"❌ Bitget connection failed: {e}")
        return False

def test_groq_connection():
    """Test Groq connection"""
    print("\nTesting Groq connection...")
    
    try:
        from groq import Groq
        from dotenv import load_dotenv
        
        load_dotenv()
        client = Groq(api_key=os.getenv('GROQ_API_KEY'))
        
        # Simple test request
        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[{"role": "user", "content": "Say 'Hello World'"}],
            max_tokens=10
        )
        
        print("✅ Groq connection successful")
        print(f"   Response: {response.choices[0].message.content}")
        return True
    except Exception as e:
        print(f"❌ Groq connection failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Trading Bot Setup Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_environment,
        test_bitget_connection,
        test_groq_connection
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nTo start the server, run:")
        print("python app.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        sys.exit(1)

if __name__ == "__main__":
    main() 