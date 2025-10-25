import axios from 'axios';
import { useState, useEffect } from 'react';
import './TradeBot.css';

function TradeBot() {
  // API base URL - will use Railway URL in production, localhost in development
  const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';
  
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [portfolio, setPortfolio] = useState(null);
  const [trades, setTrades] = useState([]);
  const [livePrice, setLivePrice] = useState(null);
  const [priceChange, setPriceChange] = useState(null);
  const [autoTraderStatus, setAutoTraderStatus] = useState(null);
  const [autoTraderHistory, setAutoTraderHistory] = useState([]);

  // Fetch portfolio data on component mount
  useEffect(() => {
    fetchPortfolio();
    fetchTrades();
    fetchLivePrice();
    fetchAutoTraderStatus();
    fetchAutoTraderHistory();
    
    // Set up live price updates every second
    const priceInterval = setInterval(fetchLivePrice, 1000);
    
    // Set up auto trader status updates every 30 seconds
    const statusInterval = setInterval(fetchAutoTraderStatus, 30000);
    
    return () => {
      clearInterval(priceInterval);
      clearInterval(statusInterval);
    };
  }, []);

  const fetchPortfolio = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/portfolio`);
      setPortfolio(response.data);
    } catch (error) {
      console.error('Error fetching portfolio:', error);
    }
  };

  const fetchTrades = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/trades?limit=10`);
      setTrades(response.data.trades);
    } catch (error) {
      console.error('Error fetching trades:', error);
    }
  };

  const fetchLivePrice = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/market-data`);
      const newPrice = response.data.current_price;
      
      // Calculate price change if we have a previous price
      if (livePrice && newPrice !== livePrice) {
        const change = newPrice - livePrice;
        const changePercent = (change / livePrice) * 100;
        setPriceChange({
          value: change,
          percent: changePercent,
          isPositive: change > 0
        });
      }
      
      setLivePrice(newPrice);
    } catch (error) {
      console.error('Error fetching live price:', error);
    }
  };

  const getTradeDecision = async () => {
    setLoading(true);
    setError(null);
    setResult(null);
    
    try {
      const response = await axios.post(`${API_BASE_URL}/api/trade-decision`, {});
    setResult(response.data);
      
      // Refresh portfolio and trades after new decision
      setTimeout(() => {
        fetchPortfolio();
        fetchTrades();
      }, 1000);
    } catch (err) {
      console.error('Error fetching trade decision:', err);
      setError(err.response?.data?.error || 'Failed to get trade decision. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const resetPortfolio = async () => {
    if (window.confirm('Are you sure you want to reset your portfolio? This will clear all trades and reset to initial balance.')) {
      try {
        await axios.post(`${API_BASE_URL}/api/reset-portfolio`);
        fetchPortfolio();
        fetchTrades();
        alert('Portfolio reset successfully!');
      } catch (error) {
        console.error('Error resetting portfolio:', error);
        alert('Failed to reset portfolio');
      }
    }
  };

  const fetchAutoTraderStatus = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/auto-trader/status`);
      setAutoTraderStatus(response.data);
    } catch (error) {
      console.error('Error fetching auto trader status:', error);
    }
  };

  const fetchAutoTraderHistory = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/auto-trader/history?limit=10`);
      setAutoTraderHistory(response.data.history);
    } catch (error) {
      console.error('Error fetching auto trader history:', error);
    }
  };

  const startAutoTrader = async () => {
    try {
      await axios.post(`${API_BASE_URL}/api/auto-trader/start`);
      fetchAutoTraderStatus();
      alert('Auto trader started successfully!');
    } catch (error) {
      console.error('Error starting auto trader:', error);
      alert('Failed to start auto trader');
    }
  };

  const stopAutoTrader = async () => {
    try {
      await axios.post(`${API_BASE_URL}/api/auto-trader/stop`);
      fetchAutoTraderStatus();
      alert('Auto trader stopped successfully!');
    } catch (error) {
      console.error('Error stopping auto trader:', error);
      alert('Failed to stop auto trader');
    }
  };

  const getActionColor = (action) => {
    switch (action?.toLowerCase()) {
      case 'buy':
        return '#10b981'; // green
      case 'sell':
        return '#ef4444'; // red
      case 'hold':
        return '#f59e0b'; // yellow
      default:
        return '#6b7280'; // gray
    }
  };

  const getActionIcon = (action) => {
    switch (action?.toLowerCase()) {
      case 'buy':
        return '📈';
      case 'sell':
        return '📉';
      case 'hold':
        return '⏸️';
      default:
        return '❓';
    }
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 2,
      maximumFractionDigits: 2
    }).format(amount);
  };

  const formatNumber = (num, decimals = 4) => {
    return parseFloat(num).toFixed(decimals);
  };

  return (
    <div className="trade-bot-container">
      <div className="trade-bot-header">
        <h1>🤖 AI Crypto Trading Bot</h1>
        <p>SOL/USDT Paper Trading powered by Groq AI</p>
        
        {/* Live Price Display */}
        {livePrice && (
          <div className="live-price-card">
            <div className="price-main">
              <span className="price-label">SOL/USDT</span>
              <span className="price-value">${formatNumber(livePrice, 4)}</span>
            </div>
            {priceChange && (
              <div className={`price-change ${priceChange.isPositive ? 'positive' : 'negative'}`}>
                <span className="change-icon">
                  {priceChange.isPositive ? '↗️' : '↘️'}
                </span>
                <span className="change-value">
                  {formatNumber(Math.abs(priceChange.value), 4)}
                </span>
                <span className="change-percent">
                  ({formatNumber(Math.abs(priceChange.percent), 2)}%)
                </span>
              </div>
            )}
            <div className="price-update-time">
              Last updated: {new Date().toLocaleTimeString()}
              <button onClick={fetchLivePrice} className="refresh-price-btn" title="Refresh price">
                🔄
              </button>
            </div>
          </div>
        )}
      </div>

      {/* Portfolio Summary */}
      {portfolio && (
        <div className="portfolio-summary">
          <div className="portfolio-card">
            <h3>💰 Perpetual Trading Portfolio</h3>
            <div className="portfolio-grid">
              <div className="portfolio-item">
                <label>Total Value</label>
                <span className="portfolio-value">{formatCurrency(portfolio.portfolio.total_value)}</span>
              </div>
              <div className="portfolio-item">
                <label>Cash Balance</label>
                <span className="portfolio-value">{formatCurrency(portfolio.portfolio.cash_balance)}</span>
              </div>
              <div className="portfolio-item">
                <label>Unrealized P&L</label>
                <span className={`portfolio-value ${portfolio.portfolio.unrealized_pnl >= 0 ? 'positive' : 'negative'}`}>
                  {formatCurrency(portfolio.portfolio.unrealized_pnl)}
                </span>
              </div>
              <div className="portfolio-item">
                <label>Return %</label>
                <span className={`portfolio-value ${portfolio.portfolio.return_percentage >= 0 ? 'positive' : 'negative'}`}>
                  {formatNumber(portfolio.portfolio.return_percentage, 2)}%
                </span>
              </div>
            </div>
            
            {/* Position Details */}
            {(portfolio.portfolio.long_positions && Object.keys(portfolio.portfolio.long_positions).length > 0) ||
             (portfolio.portfolio.short_positions && Object.keys(portfolio.portfolio.short_positions).length > 0) ? (
              <div className="positions-section">
                <h4>📊 Current Positions</h4>
                <div className="positions-grid">
                  {portfolio.portfolio.long_positions && Object.keys(portfolio.portfolio.long_positions).map(symbol => {
                    const position = portfolio.portfolio.long_positions[symbol];
                    return (
                      <div key={`long-${symbol}`} className="position-item long">
                        <div className="position-header">
                          <span className="position-type">📈 Long</span>
                          <span className="position-symbol">{symbol}</span>
                        </div>
                        <div className="position-details">
                          <span className="position-quantity">{formatNumber(position.quantity, 4)}</span>
                          <span className="position-leverage">{position.leverage}x</span>
                        </div>
                        <div className="position-pnl">
                          <span className="position-entry">Entry: ${formatNumber(position.entry_price, 4)}</span>
                          <span className={`position-unrealized ${position.unrealized_pnl >= 0 ? 'positive' : 'negative'}`}>
                            {formatCurrency(position.unrealized_pnl)}
                          </span>
                        </div>
                      </div>
                    );
                  })}
                  {portfolio.portfolio.short_positions && Object.keys(portfolio.portfolio.short_positions).map(symbol => {
                    const position = portfolio.portfolio.short_positions[symbol];
                    return (
                      <div key={`short-${symbol}`} className="position-item short">
                        <div className="position-header">
                          <span className="position-type">📉 Short</span>
                          <span className="position-symbol">{symbol}</span>
                        </div>
                        <div className="position-details">
                          <span className="position-quantity">{formatNumber(position.quantity, 4)}</span>
                          <span className="position-leverage">{position.leverage}x</span>
                        </div>
                        <div className="position-pnl">
                          <span className="position-entry">Entry: ${formatNumber(position.entry_price, 4)}</span>
                          <span className={`position-unrealized ${position.unrealized_pnl >= 0 ? 'positive' : 'negative'}`}>
                            {formatCurrency(position.unrealized_pnl)}
                          </span>
                        </div>
                      </div>
                    );
                  })}
                </div>
                
                {/* Margin Information */}
                <div className="margin-info">
                  <div className="margin-item">
                    <label>Total Margin Used</label>
                    <span>{formatCurrency(portfolio.portfolio.total_margin_used)}</span>
                  </div>
                  <div className="margin-item">
                    <label>Available Margin</label>
                    <span>{formatCurrency(portfolio.portfolio.available_margin)}</span>
                  </div>
                  <div className="margin-item">
                    <label>Margin Ratio</label>
                    <span>{(portfolio.portfolio.margin_ratio * 100).toFixed(1)}%</span>
                  </div>
                </div>
              </div>
            ) : (
              <div className="no-positions">
                <p>No open positions</p>
              </div>
            )}
            
            <div className="portfolio-actions">
              <button onClick={resetPortfolio} className="reset-button">
                🔄 Reset Portfolio
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Auto Trader Controls */}
      <div className="auto-trader-section">
        <div className="auto-trader-card">
          <h3>🤖 Auto Trader</h3>
          {autoTraderStatus && (
            <div className="auto-trader-status">
              <div className="status-indicator">
                <span className={`status-dot ${autoTraderStatus.is_running ? 'running' : 'stopped'}`}></span>
                <span className="status-text">
                  {autoTraderStatus.is_running ? 'Running' : 'Stopped'}
                </span>
              </div>
              <div className="status-details">
                <span>Interval: {autoTraderStatus.trading_interval} min</span>
                <span>Daily Trades: {autoTraderStatus.daily_trade_count}/{autoTraderStatus.max_trades_per_day}</span>
                {autoTraderStatus.next_run && (
                  <span>Next Run: {new Date(autoTraderStatus.next_run).toLocaleTimeString()}</span>
                )}
              </div>
            </div>
          )}
          
          <div className="auto-trader-controls">
            <button 
              className="auto-trader-button start"
              onClick={startAutoTrader}
              disabled={autoTraderStatus?.is_running}
            >
              🚀 Start Auto Trading
            </button>
            <button 
              className="auto-trader-button stop"
              onClick={stopAutoTrader}
              disabled={!autoTraderStatus?.is_running}
            >
              🛑 Stop Auto Trading
            </button>
          </div>
        </div>
      </div>

      <div className="trade-bot-controls">
        <button 
          className={`trade-button ${loading ? 'loading' : ''}`}
          onClick={getTradeDecision}
          disabled={loading}
        >
          {loading ? (
            <>
              <div className="spinner"></div>
              Getting Decision...
            </>
          ) : (
            'Get Manual Trade Decision'
          )}
        </button>
      </div>

      {error && (
        <div className="error-card">
          <h3>❌ Error</h3>
          <p>{error}</p>
        </div>
      )}

      {result && (
        <div className="result-container">
          <div className="decision-card">
            <div className="decision-header">
              <h2>Trading Decision</h2>
              <div 
                className="action-badge"
                style={{ backgroundColor: getActionColor(result.action) }}
              >
                {getActionIcon(result.action)} {result.action?.toUpperCase()}
              </div>
            </div>

            <div className="price-grid">
              <div className="price-item">
                <label>Entry Price</label>
                <span className="price-value">${result.entry_price?.toFixed(4)}</span>
              </div>
              <div className="price-item">
                <label>Stop Loss</label>
                <span className="price-value stop-loss">${result.stop_loss?.toFixed(4)}</span>
              </div>
              <div className="price-item">
                <label>Target Price</label>
                <span className="price-value target">${result.target_price?.toFixed(4)}</span>
              </div>
            </div>

            <div className="reason-section">
              <h3>🤔 AI Reasoning</h3>
              <p className="reason-text">{result.reason}</p>
            </div>

            {/* Paper Trade Information */}
            {result.paper_trade && (
              <div className="paper-trade-section">
                <h3>📊 Perpetual Trade Status</h3>
                {result.paper_trade.order_placed ? (
                  <div className="trade-success">
                    <p>✅ Perpetual order placed successfully!</p>
                    <div className="trade-details">
                      <span><strong>Order ID:</strong> #{result.paper_trade.order_id}</span>
                      <span><strong>Quantity:</strong> {formatNumber(result.paper_trade.quantity, 4)} SOL</span>
                      <span><strong>Leverage:</strong> {result.paper_trade.leverage}x</span>
                      <span><strong>Position Value:</strong> {formatCurrency(result.paper_trade.position_value)}</span>
                      <span><strong>Margin Used:</strong> {formatCurrency(result.paper_trade.margin_used)}</span>
                      <span><strong>Status:</strong> {result.paper_trade.order_status}</span>
                    </div>
                  </div>
                ) : (
                  <div className="trade-info">
                    <p>ℹ️ {result.paper_trade.reason}</p>
                  </div>
                )}
              </div>
            )}

            {result.market_data && (
              <div className="market-data">
                <h3>📊 Current Market Data</h3>
                <div className="market-grid">
                  <div className="market-item">
                    <label>Current Price</label>
                    <span>${result.market_data.current_price?.toFixed(4)}</span>
                  </div>
                  <div className="market-item">
                    <label>RSI</label>
                    <span>{result.market_data.rsi?.toFixed(2)}</span>
                  </div>
                  <div className="market-item">
                    <label>MACD</label>
                    <span>{result.market_data.macd?.toFixed(6)}</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Auto Trader History */}
      {autoTraderHistory.length > 0 && (
        <div className="auto-trader-history">
          <h3>📊 Auto Trader History</h3>
          <div className="history-list">
            {autoTraderHistory.map((entry, index) => (
              <div key={index} className="history-item">
                <div className="history-time">
                  {new Date(entry.timestamp).toLocaleString()}
                </div>
                <div className="history-decision">
                  <span className={`action-badge small ${entry.decision?.action}`}>
                    {getActionIcon(entry.decision?.action)} {entry.decision?.action?.toUpperCase()}
                  </span>
                  <span className="confidence">
                    {entry.decision?.confidence}% confidence
                  </span>
                </div>
                <div className="history-reason">
                  {entry.decision?.reason}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recent Trades */}
      {trades.length > 0 && (
        <div className="trades-section">
          <h3>📈 Recent Trades</h3>
          <div className="trades-list">
            {trades.slice(0, 5).map((trade) => (
              <div key={trade.id} className="trade-item">
                <div className="trade-action">
                  <span className={`action-badge small ${trade.action}`}>
                    {getActionIcon(trade.action)} {trade.action.toUpperCase()}
                  </span>
                </div>
                <div className="trade-details">
                  <span>{formatNumber(trade.quantity, 4)} SOL</span>
                  <span>${formatNumber(trade.price)}</span>
                  <span>{formatCurrency(trade.total_value)}</span>
                </div>
                <div className="trade-time">
                  {new Date(trade.timestamp).toLocaleString()}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {!result && !loading && !error && (
        <div className="welcome-card">
          <h3>🚀 Ready to Trade?</h3>
          <p>Click the button above to get an AI-powered trading decision for SOL/USDT. The bot will automatically place paper trades based on the AI recommendations.</p>
        </div>
      )}
    </div>
  );
}

export default TradeBot;
