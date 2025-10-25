# Crypto Perpetual Trading Bot Backend

A Flask-based backend for a crypto perpetual trading bot that uses Bitget price data and Groq AI to make leveraged trading decisions based on technical indicators.

## Features

- **AI-Powered Perpetual Trading**: Uses Groq's LLaMA 3 model for intelligent leveraged trading analysis
- **Automatic Trading**: Scheduled trading cycles with configurable intervals
- **Technical Indicators**: MACD, RSI, EMA-50, EMA-200, ATR for comprehensive market analysis
- **Perpetual Paper Trading**: Virtual leveraged trading system with margin management
- **Long & Short Positions**: Support for both long and short positions with leverage
- **Margin Management**: Real-time margin calculations and position tracking
- **Real-time Market Data**: Live SOL/USDT price from Bitget exchange
- **Web Dashboard**: React frontend for monitoring and control
- **Rule-based Pre-checks**: Smart filtering to avoid unnecessary AI calls
- **Structured JSON Output**: Consistent and parseable AI responses
- **Trading History**: Complete log of all trading decisions and actions

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the backend directory:

```env
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here

# Optional: Groq Model (defaults to llama3-70b-8192 for enhanced analysis)
GROQ_MODEL=llama3-70b-8192

# Auto Trader Configuration (optional)
MIN_INTERVAL_MINUTES=5
MAX_TRADES_PER_DAY=10
```

### 3. Get Groq API Key

1. Sign up at [Groq](https://console.groq.com/)
2. Create an API key in your dashboard
3. Add it to your `.env` file

## API Endpoints

### POST /api/trade-decision
Get AI-powered trading decision for SOL/USDT

**Response:**
```json
{
  "action": "buy/sell/hold",
  "entry_price": 23.45,
  "stop_loss": 22.00,
  "target_price": 25.00,
  "confidence": 85,
  "reason": "RSI oversold with MACD bullish crossover - potential long opportunity",
  "strategy": "mean_reversion",
  "market_data": {
    "current_price": 23.45,
    "macd": 0.123456,
    "macd_signal": 0.098765,
    "rsi": 35.67,
    "trend": "Uptrend",
    "timestamp": "2024-01-01T12:00:00"
  },
  "paper_trade": {
    "order_placed": true,
    "order_id": "order_123",
    "quantity": 4.26,
    "leverage": 10.0,
    "position_value": 100.0,
    "margin_used": 10.0,
    "order_status": "filled"
  }
}
```

### GET /api/market-data
Get current market data and indicators without AI analysis

### GET /api/health
Health check endpoint

### Auto Trader Endpoints

#### POST /api/auto-trader/start
Start the automatic trading system

#### POST /api/auto-trader/stop
Stop the automatic trading system

#### GET /api/auto-trader/status
Get current status of the auto trader

#### GET /api/auto-trader/history
Get trading history from auto trader

## Running the Application

### Option 1: Manual Trading (Web Interface)
```bash
python app.py
```

The server will start on `http://localhost:5000`

### Option 2: Automatic Trading (Standalone)
```bash
python run_auto_trader.py
```

This will start the auto trader independently. Make sure the Flask backend is running first.

### Option 3: Combined (Auto Trader + Web Interface)
1. Start the Flask backend: `python app.py`
2. In another terminal, start the auto trader: `python run_auto_trader.py`
3. Use the web interface to monitor and control the auto trader

## Technical Details

- **Exchange**: Bitget (public data only)
- **Symbol**: SOL/USDT Perpetual
- **Timeframe**: 1 hour
- **Data Points**: Last 100 candles
- **Indicators**: MACD, RSI, EMA-50, EMA-200, ATR
- **AI Model**: Llama3-70b-8192 (enhanced analysis, configurable)
- **Leverage**: 10x (configurable)
- **Position Types**: Long and Short positions
- **Margin Management**: Real-time margin calculations and position tracking
- **Opportunity-Based Trading**: Makes decisions when market conditions are favorable
- **Minimum Check Interval**: 5 minutes between opportunity checks
- **Daily Limits**: Configurable max trades per day (default: 10)
- **Confidence Threshold**: 70% minimum for trade execution

## Error Handling

- Invalid JSON responses from OpenAI are returned with the raw response
- Network errors are handled gracefully
- All endpoints return appropriate HTTP status codes

## Security Notes

- This is for paper trading only
- No real orders are placed
- API keys are loaded from environment variables
- CORS is enabled for frontend integration 