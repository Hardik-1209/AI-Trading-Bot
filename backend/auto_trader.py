import time
import threading
import schedule
import requests
import json
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AutoTrader:
    def __init__(self, api_base_url=None):
        # Use Railway URL if available, otherwise localhost
        if api_base_url is None:
            api_base_url = os.getenv('RAILWAY_URL', "http://localhost:5000")
        self.api_base_url = api_base_url
        self.is_running = False
        self.trading_thread = None
        self.last_decision = None
        self.trading_history = []
        
        # Trading configuration
        self.min_interval = int(os.getenv('MIN_INTERVAL_MINUTES', 5))  # Minimum time between checks
        self.max_trades_per_day = int(os.getenv('MAX_TRADES_PER_DAY', 10))
        self.daily_trade_count = 0
        self.last_trade_date = None
        self.last_check_time = None
        
        # Opportunity detection settings
        self.opportunity_thresholds = {
            'rsi_oversold': 30,      # RSI below this = long opportunity
            'rsi_overbought': 70,    # RSI above this = short opportunity
            'macd_crossover': 0.001, # MACD crossover threshold
            'price_change': 0.02,    # 2% price change = opportunity
            'volume_spike': 1.5,     # 50% volume increase = opportunity
            'trend_strength': 0.05   # 5% trend strength for opportunities
        }
        
        print(f"🤖 AutoTrader initialized with opportunity-based trading")
        print(f"   Minimum interval: {self.min_interval} minutes")
        print(f"   Max trades per day: {self.max_trades_per_day}")
    
    def reset_daily_count(self):
        """Reset daily trade count if it's a new day"""
        today = datetime.now().date()
        if self.last_trade_date != today:
            self.daily_trade_count = 0
            self.last_trade_date = today
            print(f"📅 New trading day: {today}")
    
    def get_trading_decision(self):
        """Get trading decision from the API"""
        try:
            response = requests.post(f"{self.api_base_url}/api/trade-decision", timeout=30)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"❌ API Error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"❌ Error getting trading decision: {e}")
            return None
    
    def log_trading_decision(self, decision):
        """Log the trading decision"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'decision': decision
        }
        self.trading_history.append(log_entry)
        
        # Keep only last 100 entries
        if len(self.trading_history) > 100:
            self.trading_history = self.trading_history[-100:]
        
        # Save to file
        self.save_trading_log()
    
    def save_trading_log(self):
        """Save trading history to file"""
        try:
            with open('auto_trading_log.json', 'w') as f:
                json.dump({
                    'last_updated': datetime.now().isoformat(),
                    'trading_history': self.trading_history,
                    'daily_trade_count': self.daily_trade_count,
                    'last_trade_date': self.last_trade_date.isoformat() if self.last_trade_date else None
                }, f, indent=2)
        except Exception as e:
            print(f"❌ Error saving trading log: {e}")
    
    def load_trading_log(self):
        """Load trading history from file"""
        try:
            if os.path.exists('auto_trading_log.json'):
                with open('auto_trading_log.json', 'r') as f:
                    data = json.load(f)
                    self.trading_history = data.get('trading_history', [])
                    self.daily_trade_count = data.get('daily_trade_count', 0)
                    last_date = data.get('last_trade_date')
                    if last_date:
                        self.last_trade_date = datetime.fromisoformat(last_date).date()
                    print(f"📊 Loaded {len(self.trading_history)} trading decisions from log")
        except Exception as e:
            print(f"❌ Error loading trading log: {e}")
    
    def detect_opportunity(self, market_data):
        """Detect trading opportunities based on market conditions for perpetual trading"""
        try:
            # Get current market data
            response = requests.get(f"{self.api_base_url}/api/market-data", timeout=10)
            if response.status_code != 200:
                return False
            
            data = response.json()
            
            # Check minimum time interval
            if self.last_check_time:
                time_since_last = (datetime.now() - self.last_check_time).total_seconds() / 60
                if time_since_last < self.min_interval:
                    return False
            
            # Opportunity detection logic for perpetual trading
            long_opportunities = []
            short_opportunities = []
            
            # RSI opportunities
            rsi = data.get('rsi', 50)
            if rsi < self.opportunity_thresholds['rsi_oversold']:
                long_opportunities.append(f"RSI oversold ({rsi:.2f}) - potential long")
            elif rsi > self.opportunity_thresholds['rsi_overbought']:
                short_opportunities.append(f"RSI overbought ({rsi:.2f}) - potential short")
            
            # MACD opportunities
            macd = data.get('macd', 0)
            macd_signal = data.get('macd_signal', 0)
            macd_histogram = data.get('macd_histogram', 0)
            
            if abs(macd - macd_signal) > self.opportunity_thresholds['macd_crossover']:
                if macd > macd_signal and macd_histogram > 0:
                    long_opportunities.append("MACD bullish crossover - potential long")
                elif macd < macd_signal and macd_histogram < 0:
                    short_opportunities.append("MACD bearish crossover - potential short")
            
            # Trend opportunities
            ema_50 = data.get('ema_50', 0)
            ema_200 = data.get('ema_200', 0)
            if ema_50 > 0 and ema_200 > 0:
                trend_strength = abs(ema_50 - ema_200) / ema_200
                if trend_strength > self.opportunity_thresholds['trend_strength']:
                    if ema_50 > ema_200:
                        long_opportunities.append("Strong uptrend - potential long")
                    else:
                        short_opportunities.append("Strong downtrend - potential short")
            
            # ATR volatility opportunities
            atr = data.get('atr', 0)
            current_price = data.get('current_price', 0)
            if atr > 0 and current_price > 0:
                volatility_ratio = atr / current_price
                if volatility_ratio > 0.03:  # 3% volatility
                    if data.get('trend') == 'Uptrend':
                        long_opportunities.append("High volatility uptrend - potential long")
                    else:
                        short_opportunities.append("High volatility downtrend - potential short")
            
            # Update last check time
            self.last_check_time = datetime.now()
            
            # Return opportunity details
            all_opportunities = long_opportunities + short_opportunities
            if all_opportunities:
                print(f"🎯 Perpetual Trading Opportunities:")
                if long_opportunities:
                    print(f"   📈 Long opportunities: {', '.join(long_opportunities)}")
                if short_opportunities:
                    print(f"   📉 Short opportunities: {', '.join(short_opportunities)}")
                return {
                    'has_opportunity': True,
                    'long_opportunities': long_opportunities,
                    'short_opportunities': short_opportunities,
                    'market_data': data
                }
            
            return {'has_opportunity': False}
            
        except Exception as e:
            print(f"❌ Error detecting opportunities: {e}")
            return {'has_opportunity': False}

    def should_trade(self, decision):
        """Determine if we should execute the trade based on rules"""
        if not decision or decision.get('action') == 'hold':
            return False
        
        # Check daily trade limit
        self.reset_daily_count()
        if self.daily_trade_count >= self.max_trades_per_day:
            print(f"⚠️ Daily trade limit reached ({self.max_trades_per_day})")
            return False
        
        # Check confidence threshold
        confidence = decision.get('confidence', 0)
        if confidence < 70:
            print(f"⚠️ Low confidence ({confidence}%) - skipping trade")
            return False
        
        # Check if this is a duplicate decision
        if self.last_decision and self.last_decision.get('action') == decision.get('action'):
            print(f"⚠️ Duplicate {decision.get('action')} action - skipping")
            return False
        
        return True
    
    def execute_trading_cycle(self):
        """Execute one complete trading cycle for perpetual trading"""
        print(f"\n🔄 Perpetual Trading cycle started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        try:
            # First, check for trading opportunities
            opportunity_result = self.detect_opportunity(None)
            if not opportunity_result.get('has_opportunity', False):
                print("⏸️ No perpetual trading opportunities detected - skipping cycle")
                return
            
            # Get trading decision
            decision = self.get_trading_decision()
            if not decision:
                print("❌ No trading decision received")
                return
            
            # Log the decision
            self.log_trading_decision(decision)
            
            # Display decision details
            action = decision.get('action', 'unknown')
            confidence = decision.get('confidence', 0)
            reason = decision.get('reason', 'No reason provided')
            strategy = decision.get('strategy', 'unknown')
            
            print(f"📊 Perpetual Trading Decision:")
            print(f"   Action: {action.upper()}")
            print(f"   Confidence: {confidence}%")
            print(f"   Strategy: {strategy}")
            print(f"   Reason: {reason}")
            
            # Check if we should trade
            if self.should_trade(decision):
                self.daily_trade_count += 1
                self.last_decision = decision
                print(f"✅ Perpetual trade executed! Daily count: {self.daily_trade_count}/{self.max_trades_per_day}")
            else:
                print("⏸️ Trade skipped based on rules")
            
            # Display paper trade info if available
            if 'paper_trade' in decision:
                paper_trade = decision['paper_trade']
                if paper_trade.get('order_placed'):
                    print(f"📋 Paper Trade: Order #{paper_trade.get('order_id')} - {paper_trade.get('order_status')}")
                else:
                    print(f"📋 Paper Trade: {paper_trade.get('reason', 'No trade placed')}")
            
        except Exception as e:
            print(f"❌ Error in trading cycle: {e}")
    
    def start(self):
        """Start the automatic trading system"""
        if self.is_running:
            print("⚠️ AutoTrader is already running")
            return
        
        print(f"🚀 Starting AutoTrader with opportunity-based trading...")
        
        # Load previous trading log
        self.load_trading_log()
        
        # Schedule opportunity checks
        schedule.every(self.min_interval).minutes.do(self.execute_trading_cycle)
        
        # Execute initial trading cycle
        self.execute_trading_cycle()
        
        self.is_running = True
        
        # Start the scheduling thread
        self.trading_thread = threading.Thread(target=self._run_scheduler, daemon=True)
        self.trading_thread.start()
        
        print(f"✅ AutoTrader started successfully!")
        print(f"📅 Checking for opportunities every {self.min_interval} minutes")
    
    def stop(self):
        """Stop the automatic trading system"""
        if not self.is_running:
            print("⚠️ AutoTrader is not running")
            return
        
        print("🛑 Stopping AutoTrader...")
        self.is_running = False
        schedule.clear()
        
        if self.trading_thread:
            self.trading_thread.join(timeout=5)
        
        print("✅ AutoTrader stopped")
    
    def _run_scheduler(self):
        """Run the scheduler in a separate thread"""
        while self.is_running:
            schedule.run_pending()
            time.sleep(1)
    
    def get_status(self):
        """Get current status of the auto trader"""
        next_run = None
        if schedule.jobs:
            next_run_obj = schedule.next_run()
            if next_run_obj:
                next_run = next_run_obj.isoformat()
        
        return {
            'is_running': self.is_running,
            'trading_interval': self.min_interval,
            'daily_trade_count': self.daily_trade_count,
            'max_trades_per_day': self.max_trades_per_day,
            'last_decision': self.last_decision,
            'next_run': next_run
        }
    
    def get_trading_history(self, limit=20):
        """Get recent trading history"""
        return self.trading_history[-limit:] if self.trading_history else []

# Global auto trader instance
auto_trader = AutoTrader()

if __name__ == "__main__":
    # Start the auto trader
    auto_trader.start()
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n🛑 Received interrupt signal")
        auto_trader.stop() 