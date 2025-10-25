#!/usr/bin/env python3
"""
Standalone Auto Trader Script
Run this script to start the automatic trading system independently.
"""

import os
import sys
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from auto_trader import AutoTrader

def main():
    print("🤖 Crypto Trading Bot - Auto Trader")
    print("=" * 50)
    
    # Check if Groq API key is set
    if not os.getenv('GROQ_API_KEY'):
        print("❌ Error: GROQ_API_KEY not found in environment variables.")
        print("Please create a .env file with your Groq API key:")
        print("GROQ_API_KEY=your_api_key_here")
        return
    
    # Check if Flask backend is running
    print("🔍 Checking if Flask backend is running...")
    try:
        import requests
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code == 200:
            print("✅ Flask backend is running")
        else:
            print("❌ Flask backend is not responding properly")
            return
    except Exception as e:
        print(f"❌ Cannot connect to Flask backend: {e}")
        print("Please start the Flask backend first with: python app.py")
        return
    
    # Initialize auto trader
    auto_trader = AutoTrader()
    
    print(f"📊 Auto Trader Configuration:")
    print(f"   Trading Interval: {auto_trader.trading_interval} minutes")
    print(f"   Max Trades Per Day: {auto_trader.max_trades_per_day}")
    print(f"   API Base URL: {auto_trader.api_base_url}")
    print()
    
    try:
        # Start the auto trader
        auto_trader.start()
        
        print("🚀 Auto Trader is now running!")
        print("Press Ctrl+C to stop the auto trader")
        print()
        
        # Keep the script running
        while True:
            time.sleep(60)
            
    except KeyboardInterrupt:
        print("\n🛑 Received interrupt signal")
        auto_trader.stop()
        print("✅ Auto Trader stopped successfully")
    except Exception as e:
        print(f"❌ Error running auto trader: {e}")
        auto_trader.stop()

if __name__ == "__main__":
    main() 