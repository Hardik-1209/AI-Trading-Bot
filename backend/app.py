import os
import json
import ccxt
import pandas as pd
import numpy as np
from ta.trend import MACD
from ta.momentum import RSIIndicator
from flask import Flask, jsonify, request
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv
from models.paper_trade import PaperTrade
from auto_trader import auto_trader

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Allow React to talk to Flask

# Initialize Groq client
groq_client = Groq(api_key=os.getenv('GROQ_API_KEY'))

# Initialize Bitget exchange
exchange = ccxt.bitget({
    'apiKey': '',  # Not needed for public data
    'secret': '',  # Not needed for public data
    'password': '',  # Not needed for public data
    'sandbox': False,  # Use live exchange
})

# Initialize paper trading system
paper_trade = PaperTrade(initial_balance=10000.0)

def fetch_ohlcv_data(symbol='SOL/USDT', timeframe='1h', limit=100):
    """Fetch OHLCV data from Bitget"""
    try:
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        # Create DataFrame with proper column names
        df = pd.DataFrame(ohlcv)
        df.columns = ['timestamp', 'open', 'high', 'low', 'close', 'volume']
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        return df
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

def calculate_indicators(df):
    """Calculate comprehensive technical indicators"""
    try:
        # Calculate MACD
        macd = MACD(df['close'])
        df['macd'] = macd.macd()
        df['macd_signal'] = macd.macd_signal()
        df['macd_histogram'] = macd.macd_diff()
        
        # Calculate RSI
        df['rsi'] = RSIIndicator(df['close']).rsi()
        
        # Calculate EMAs for trend detection
        df['ema_50'] = df['close'].ewm(span=50).mean()
        df['ema_200'] = df['close'].ewm(span=200).mean()
        
        # Calculate ATR (Average True Range)
        high_low = df['high'] - df['low']
        high_close = np.abs(df['high'] - df['close'].shift())
        low_close = np.abs(df['low'] - df['close'].shift())
        true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        df['atr'] = true_range.rolling(window=14).mean()
        
        return df
    except Exception as e:
        print(f"Error calculating indicators: {e}")
        return None

def create_analysis_prompt(df):
    """Create an enhanced prompt for Groq analysis with comprehensive market data for perpetual trading"""
    latest = df.iloc[-1]
    
    # Get last 10 closing prices
    last_10_prices = df['close'].tail(10).tolist()
    
    # Determine trend using EMA
    ema_50 = latest['ema_50']
    ema_200 = latest['ema_200']
    trend = "Uptrend" if ema_50 > ema_200 else "Downtrend"
    
    # Get current ATR
    atr = latest['atr'] if not pd.isna(latest['atr']) else 0
    
    prompt = f"""
You are an expert perpetual trading bot for crypto futures.

Analyze the following SOL/USDT perpetual data:
- Last 10 closing prices: {last_10_prices}
- MACD Line: {latest['macd']:.6f}, Signal: {latest['macd_signal']:.6f}, Histogram: {latest['macd_histogram']:.6f}
- RSI: {latest['rsi']:.2f}
- EMA-50: {ema_50:.4f}, EMA-200: {ema_200:.4f} → Detected Trend: {trend}
- ATR: {atr:.4f}
- Current Price: ${latest['close']:.4f}

Provide your perpetual trading recommendation in this exact JSON format:
{{
  "action": "buy/sell/hold",
  "entry_price": <float>,
  "stop_loss": <float>,
  "target_price": <float>,
  "confidence": <0-100>,
  "reason": "<short explanation>",
  "strategy": "momentum / mean reversion / breakout / support bounce / trend_following"
}}

Only return valid JSON. No extra text or markdown.

Perpetual Trading Guidelines:
- "buy" = Open long position (profit when price goes up)
- "sell" = Open short position OR close existing long position (profit when price goes down)
- Use ATR for stop-loss and target calculations (1-2x ATR for stops, 2-3x ATR for targets)
- Consider trend direction from EMAs for position bias
- RSI extremes (<30 oversold = long opportunity, >70 overbought = short opportunity)
- MACD crossovers and histogram momentum for entry timing
- Price action patterns from recent closes for confirmation
- Account for leverage risk - tighter stops may be needed
"""
    
    return prompt

def get_groq_analysis(prompt):
    """Get trading analysis from Groq using LLaMA 3"""
    try:
        # Use llama3-70b-8192 for enhanced analysis
        model = os.getenv('GROQ_MODEL', 'llama3-70b-8192')
        
        response = groq_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a professional trading assistant. Respond with ONLY valid JSON. No extra text or markdown."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,  # Very low temperature for consistent responses
            max_tokens=300  # Increased tokens for more detailed analysis
        )
        
        content = response.choices[0].message.content
        if content:
            print(f"Groq raw response: {content}")
            return content.strip()
        else:
            print("Groq returned empty response")
            return None
    except Exception as e:
        print(f"Error getting Groq analysis: {e}")
        return None

def parse_groq_response(response_text):
    """Parse Groq response and validate enhanced JSON structure"""
    try:
        # Clean the response (remove any markdown formatting)
        cleaned_response = response_text.strip()
        
        # Remove markdown code blocks
        if cleaned_response.startswith('```json'):
            cleaned_response = cleaned_response[7:]
        elif cleaned_response.startswith('```'):
            cleaned_response = cleaned_response[3:]
        if cleaned_response.endswith('```'):
            cleaned_response = cleaned_response[:-3]
        
        # Find JSON object in the response
        start_idx = cleaned_response.find('{')
        end_idx = cleaned_response.rfind('}') + 1
        
        if start_idx == -1 or end_idx == 0:
            raise ValueError("No JSON object found in response")
        
        json_str = cleaned_response[start_idx:end_idx]
        
        # Try to parse JSON
        try:
            result = json.loads(json_str)
        except json.JSONDecodeError as e:
            print(f"JSON decode error: {e}")
            print(f"Raw JSON string: {json_str}")
            raise
        
        # Validate required fields
        required_fields = ['action', 'entry_price', 'stop_loss', 'target_price', 'reason']
        for field in required_fields:
            if field not in result:
                raise ValueError(f"Missing required field: {field}")
        
        # Validate action
        if result['action'] not in ['buy', 'sell', 'hold']:
            raise ValueError("Action must be 'buy', 'sell', or 'hold'")
        
        # Validate numeric fields and convert to float if needed
        for field in ['entry_price', 'stop_loss', 'target_price']:
            if not isinstance(result[field], (int, float)):
                try:
                    result[field] = float(result[field])
                except (ValueError, TypeError):
                    raise ValueError(f"{field} must be a number")
        
        # Add optional fields with defaults
        if 'confidence' not in result:
            result['confidence'] = 50
        if 'strategy' not in result:
            result['strategy'] = 'momentum'
        
        # Validate confidence
        if not isinstance(result['confidence'], (int, float)):
            try:
                result['confidence'] = float(result['confidence'])
            except (ValueError, TypeError):
                result['confidence'] = 50
        
        # Ensure confidence is between 0-100
        result['confidence'] = max(0, min(100, result['confidence']))
        
        return result
    except Exception as e:
        print(f"Error parsing Groq response: {e}")
        print(f"Raw response: {response_text}")
        return None

@app.route('/api/trade-decision', methods=['POST'])
def trade_decision():
    """Main endpoint for getting trading decisions"""
    try:
        # Fetch OHLCV data
        df = fetch_ohlcv_data()
        if df is None:
            return jsonify({"error": "Failed to fetch market data"}), 500
        
        # Calculate technical indicators
        df = calculate_indicators(df)
        if df is None:
            return jsonify({"error": "Failed to calculate indicators"}), 500
        
        # Create analysis prompt
        prompt = create_analysis_prompt(df)
        
        # Rule-based pre-check
        latest = df.iloc[-1]
        rsi = float(latest['rsi'])
        macd_histogram = float(latest['macd_histogram'])
        
        # Check if RSI < 55 or MACD histogram is falling
        if rsi < 55 or macd_histogram < 0:
            print("Rule-based pre-check triggered: RSI < 55 or falling MACD histogram")
            parsed_result = {
                "action": "hold",
                "entry_price": float(latest['close']),
                "stop_loss": float(latest['close']) * 0.95,
                "target_price": float(latest['close']) * 1.05,
                "confidence": 75,
                "reason": f"Rule-based hold: RSI ({rsi:.2f}) < 55 or falling MACD histogram ({macd_histogram:.6f})",
                "strategy": "risk_management"
            }
        else:
            # Get Groq analysis
            groq_response = get_groq_analysis(prompt)
            if groq_response is None:
                return jsonify({"error": "Failed to get AI analysis"}), 500
            
            # Parse and validate response
            parsed_result = parse_groq_response(groq_response)
            if parsed_result is None:
                # Try to create a fallback response based on market data
                print("Creating fallback response due to parsing failure")
                current_price = float(latest['close'])
                
                # Enhanced fallback logic
                if rsi < 30:
                    action = "buy"
                    reason = "RSI indicates oversold conditions"
                    strategy = "mean_reversion"
                elif rsi > 70:
                    action = "sell"
                    reason = "RSI indicates overbought conditions"
                    strategy = "mean_reversion"
                else:
                    action = "hold"
                    reason = "Market conditions are neutral"
                    strategy = "momentum"
                
                parsed_result = {
                    "action": action,
                    "entry_price": current_price,
                    "stop_loss": current_price * 0.95,  # 5% below current price
                    "target_price": current_price * 1.05,  # 5% above current price
                    "confidence": 60,
                    "reason": f"Fallback decision: {reason} (RSI: {rsi:.2f})",
                    "strategy": strategy
                }
        
        # Add market data to response
        latest = df.iloc[-1]
        current_price = float(latest['close'])
        
        result = {
            **parsed_result,
            "market_data": {
                "current_price": current_price,
                "macd": float(latest['macd']),
                "macd_signal": float(latest['macd_signal']),
                "macd_histogram": float(latest['macd_histogram']),
                "rsi": float(latest['rsi']),
                "ema_50": float(latest['ema_50']),
                "ema_200": float(latest['ema_200']),
                "atr": float(latest['atr']) if not pd.isna(latest['atr']) else 0,
                "trend": "Uptrend" if latest['ema_50'] > latest['ema_200'] else "Downtrend",
                "timestamp": latest['timestamp'].isoformat()
            }
        }
        
        # Automatically place paper trade if action is buy or sell
        if parsed_result['action'] in ['buy', 'sell']:
            symbol = 'SOL/USDT'
            
            # Calculate position size based on available margin
            if parsed_result['action'] == 'buy':
                # For long positions, use 10% of available margin
                available_margin = paper_trade.balance
                position_size_usd = available_margin * 0.1  # 10% of available margin
                quantity = position_size_usd / current_price
            else:  # sell
                # Check if we have existing long position to close
                current_position = paper_trade.positions.get(symbol)
                if current_position and current_position['quantity'] > 0:
                    # Close 50% of existing long position
                    quantity = current_position['quantity'] * 0.5
                else:
                    # Open new short position with 10% of available margin
                    available_margin = paper_trade.balance
                    position_size_usd = available_margin * 0.1
                    quantity = position_size_usd / current_price
            
            if quantity > 0:
                order = paper_trade.place_order(
                    symbol=symbol,
                    action=parsed_result['action'],
                    quantity=quantity,
                    price=current_price,
                    stop_loss=parsed_result.get('stop_loss'),
                    target_price=parsed_result.get('target_price'),
                    reason=parsed_result.get('reason', 'AI Trading Decision'),
                    leverage=10.0  # Use 10x leverage for perpetual trading
                )
                
                # Add order information to response
                result['paper_trade'] = {
                    'order_placed': True,
                    'order_id': order['id'],
                    'quantity': quantity,
                    'leverage': order.get('leverage', 10.0),
                    'position_value': order.get('position_value', quantity * current_price),
                    'margin_used': order.get('margin_used', (quantity * current_price) / 10.0),
                    'order_status': order['status']
                }
            else:
                result['paper_trade'] = {
                    'order_placed': False,
                    'reason': 'Insufficient margin or position for trade'
                }
        else:
            result['paper_trade'] = {
                'order_placed': False,
                'reason': 'Hold action - no trade placed'
            }
        
        return jsonify(result)
        
    except Exception as e:
        print(f"Error in trade_decision endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "message": "Trading bot is running"})

@app.route('/api/test-groq', methods=['GET'])
def test_groq():
    """Test Groq connection with a simple request"""
    try:
        response = groq_client.chat.completions.create(
            model=os.getenv('GROQ_MODEL', 'llama3-70b-8192'),
            messages=[
                {"role": "system", "content": "Respond with only valid JSON."},
                {"role": "user", "content": "Return this exact JSON: {\"test\": \"success\"}"}
            ],
            temperature=0.1,
            max_tokens=50
        )
        
        content = response.choices[0].message.content
        return jsonify({
            "status": "success",
            "groq_response": content,
            "message": "Groq connection working"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "message": "Groq connection failed"
        }), 500

@app.route('/api/market-data', methods=['GET'])
def get_market_data():
    """Get current market data without AI analysis"""
    try:
        df = fetch_ohlcv_data()
        if df is None:
            return jsonify({"error": "Failed to fetch market data"}), 500
        
        df = calculate_indicators(df)
        if df is None:
            return jsonify({"error": "Failed to calculate indicators"}), 500
        
        latest = df.iloc[-1]
        current_price = float(latest['close'])
        
        return jsonify({
            "symbol": "SOL/USDT",
            "current_price": current_price,
            "macd": float(latest['macd']),
            "macd_signal": float(latest['macd_signal']),
            "macd_histogram": float(latest['macd_histogram']),
            "rsi": float(latest['rsi']),
            "ema_50": float(latest['ema_50']),
            "ema_200": float(latest['ema_200']),
            "atr": float(latest['atr']) if not pd.isna(latest['atr']) else 0,
            "trend": "Uptrend" if latest['ema_50'] > latest['ema_200'] else "Downtrend",
            "timestamp": latest['timestamp'].isoformat(),
            "exchange": "Bitget"
        })
        
    except Exception as e:
        print(f"Error in market_data endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/portfolio', methods=['GET'])
def get_portfolio():
    """Get current portfolio status"""
    try:
        # Get current SOL price
        df = fetch_ohlcv_data()
        if df is None:
            return jsonify({"error": "Failed to fetch market data"}), 500
        
        current_price = float(df.iloc[-1]['close'])
        current_prices = {'SOL/USDT': current_price}
        
        portfolio = paper_trade.get_portfolio_value(current_prices)
        statistics = paper_trade.get_statistics()
        
        return jsonify({
            "portfolio": portfolio,
            "statistics": statistics,
            "current_sol_price": current_price
        })
        
    except Exception as e:
        print(f"Error in portfolio endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/trades', methods=['GET'])
def get_trades():
    """Get trade history"""
    try:
        limit = request.args.get('limit', 50, type=int)
        trades = paper_trade.get_trade_history(limit)
        return jsonify({"trades": trades})
        
    except Exception as e:
        print(f"Error in trades endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get order history"""
    try:
        limit = request.args.get('limit', 50, type=int)
        orders = paper_trade.get_order_history(limit)
        return jsonify({"orders": orders})
        
    except Exception as e:
        print(f"Error in orders endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/reset-portfolio', methods=['POST'])
def reset_portfolio():
    """Reset portfolio to initial state"""
    try:
        paper_trade.reset_portfolio()
        return jsonify({"message": "Portfolio reset successfully"})
        
    except Exception as e:
        print(f"Error in reset-portfolio endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500

# Auto Trader Control Endpoints
@app.route('/api/auto-trader/start', methods=['POST'])
def start_auto_trader():
    """Start the automatic trading system"""
    try:
        auto_trader.start()
        return jsonify({
            "message": "Auto trader started successfully",
            "status": auto_trader.get_status()
        })
    except Exception as e:
        print(f"Error starting auto trader: {e}")
        return jsonify({"error": "Failed to start auto trader"}), 500

@app.route('/api/auto-trader/stop', methods=['POST'])
def stop_auto_trader():
    """Stop the automatic trading system"""
    try:
        auto_trader.stop()
        return jsonify({
            "message": "Auto trader stopped successfully",
            "status": auto_trader.get_status()
        })
    except Exception as e:
        print(f"Error stopping auto trader: {e}")
        return jsonify({"error": "Failed to stop auto trader"}), 500

@app.route('/api/auto-trader/status', methods=['GET'])
def get_auto_trader_status():
    """Get the current status of the auto trader"""
    try:
        return jsonify(auto_trader.get_status())
    except Exception as e:
        print(f"Error getting auto trader status: {e}")
        return jsonify({"error": "Failed to get auto trader status"}), 500

@app.route('/api/auto-trader/history', methods=['GET'])
def get_auto_trader_history():
    """Get the trading history from auto trader"""
    try:
        limit = request.args.get('limit', 20, type=int)
        history = auto_trader.get_trading_history(limit)
        return jsonify({"history": history})
    except Exception as e:
        print(f"Error getting auto trader history: {e}")
        return jsonify({"error": "Failed to get auto trader history"}), 500

if __name__ == '__main__':
    # Check if Groq API key is set
    if not os.getenv('GROQ_API_KEY'):
        print("Warning: GROQ_API_KEY not found in environment variables.")
        print("Please set GROQ_API_KEY in Railway environment variables.")
    
    # Get port from Railway environment or use default
    port = int(os.getenv('PORT', 5000))
    
    app.run(debug=False, host='0.0.0.0', port=port)
