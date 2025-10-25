# 🤖 Crypto Perpetual Trading Bot

An AI-powered crypto perpetual trading bot that uses Groq's LLaMA 3 model for intelligent leveraged trading decisions. Features paper trading with margin management, long/short positions, and real-time market analysis.

## 🚀 Features

- **AI-Powered Trading**: Uses Groq's LLaMA 3 model for intelligent trading decisions
- **Perpetual Trading**: Support for leveraged long and short positions
- **Margin Management**: Real-time margin calculations and position tracking
- **Technical Analysis**: MACD, RSI, EMA-50, EMA-200, ATR indicators
- **Paper Trading**: Virtual trading system with portfolio management
- **Auto Trading**: Opportunity-based automatic trading with configurable limits
- **Web Dashboard**: React frontend for monitoring and control
- **Real-time Data**: Live SOL/USDT price from Bitget exchange

## 📁 Project Structure

```
trading-bot/
├── backend/
│   ├── app.py                 # Flask API server
│   ├── auto_trader.py         # Automatic trading system
│   ├── models/
│   │   └── paper_trade.py     # Paper trading model
│   ├── requirements.txt       # Python dependencies
│   └── README.md             # Backend documentation
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── TradeBot.js   # Main trading interface
│   │   │   └── TradeBot.css  # Component styles
│   │   └── App.js            # React app
│   ├── package.json          # Node.js dependencies
│   └── README.md             # Frontend documentation
├── Procfile                  # Railway deployment config
├── railway.json             # Railway configuration
├── requirements.txt         # Root dependencies
├── runtime.txt              # Python version
├── deploy.sh                # Deployment script
├── test_deployment.py       # Deployment test
└── DEPLOYMENT.md            # Deployment guide
```

## 🛠️ Local Development

### Prerequisites

- Python 3.11+
- Node.js 16+
- Groq API key

### Backend Setup

1. **Install dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Set up environment variables:**
```bash
# Create .env file
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
echo "GROQ_MODEL=llama3-70b-8192" >> .env
```

3. **Start the server:**
```bash
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Install dependencies:**
```bash
cd frontend
npm install
```

2. **Start the development server:**
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## 🚀 Deployment

### Backend Deployment (Railway)

1. **Test deployment readiness:**
```bash
python test_deployment.py
```

2. **Run deployment script:**
```bash
./deploy.sh
```

3. **Deploy to Railway:**
   - Go to [railway.app](https://railway.app)
   - Sign in with GitHub
   - Create new project from your repository
   - Set environment variables:
     - `GROQ_API_KEY=your_api_key`
     - `GROQ_MODEL=llama3-70b-8192`

### Frontend Deployment

After backend is deployed, deploy the frontend:

1. **Prepare frontend:**
```bash
cd frontend
./deploy.sh https://your-app.railway.app
```

2. **Deploy to Vercel (Recommended):**
   - Go to [vercel.com](https://vercel.com)
   - Sign in with GitHub
   - Create new project from your repository
   - Set root directory to `frontend`
   - Set environment variable: `REACT_APP_API_URL=https://your-app.railway.app`

### Alternative Frontend Platforms

- **Netlify**: See [frontend/DEPLOYMENT.md](frontend/DEPLOYMENT.md)
- **Railway**: Add as second service in same project

### Manual Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed backend instructions.
See [frontend/DEPLOYMENT.md](frontend/DEPLOYMENT.md) for detailed frontend instructions.

## 📊 API Endpoints

### Trading
- `POST /api/trade-decision` - Get AI trading decision
- `GET /api/market-data` - Get current market data
- `GET /api/portfolio` - Get portfolio status
- `GET /api/trades` - Get trade history
- `GET /api/orders` - Get order history

### Auto Trading
- `POST /api/auto-trader/start` - Start auto trading
- `POST /api/auto-trader/stop` - Stop auto trading
- `GET /api/auto-trader/status` - Get auto trader status
- `GET /api/auto-trader/history` - Get trading history

### System
- `GET /api/health` - Health check
- `GET /api/test-groq` - Test Groq connection

## 🤖 How It Works

### Trading Logic

1. **Market Analysis**: Fetches SOL/USDT data from Bitget
2. **Technical Indicators**: Calculates MACD, RSI, EMAs, ATR
3. **AI Decision**: Uses Groq LLaMA 3 for trading recommendations
4. **Opportunity Detection**: Checks for favorable market conditions
5. **Position Management**: Opens/closes long/short positions with leverage
6. **Risk Management**: Implements stop-loss and target prices

### Perpetual Trading Features

- **Leverage**: 10x leverage (configurable)
- **Long Positions**: Profit when price goes up
- **Short Positions**: Profit when price goes down
- **Margin Management**: Real-time margin usage tracking
- **Position Tracking**: Entry price, quantity, P&L calculations

### Auto Trading

- **Opportunity-Based**: Only trades when conditions are favorable
- **Daily Limits**: Configurable max trades per day (default: 10)
- **Confidence Threshold**: Minimum 70% confidence for trades
- **Interval**: Checks every 5 minutes (configurable)

## 🔧 Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `GROQ_API_KEY` | Required | Your Groq API key |
| `GROQ_MODEL` | `llama3-70b-8192` | AI model to use |
| `MIN_INTERVAL_MINUTES` | `5` | Auto trader check interval |
| `MAX_TRADES_PER_DAY` | `10` | Daily trade limit |

### Trading Parameters

- **Initial Balance**: $10,000 (configurable)
- **Position Size**: 10% of available margin per trade
- **Leverage**: 10x (configurable)
- **Stop Loss**: Based on ATR (1-2x ATR)
- **Target Price**: Based on ATR (2-3x ATR)

## 📈 Portfolio Management

### Position Types

- **Long Positions**: Buy when AI recommends "buy"
- **Short Positions**: Sell when AI recommends "sell"
- **Position Closing**: Partial or full position closure

### Risk Management

- **Margin Ratio**: Tracks margin usage vs available margin
- **Position Limits**: Configurable position sizes
- **Daily Limits**: Prevents overtrading
- **Confidence Filter**: Only trades with high confidence

## 🎯 Usage Examples

### Manual Trading

1. **Get Trading Decision:**
```bash
curl -X POST https://your-app.railway.app/api/trade-decision
```

2. **Check Portfolio:**
```bash
curl https://your-app.railway.app/api/portfolio
```

3. **Start Auto Trading:**
```bash
curl -X POST https://your-app.railway.app/api/auto-trader/start
```

### Web Interface

1. Open the web dashboard
2. Click "Get Manual Trade Decision" for immediate analysis
3. Monitor portfolio and positions in real-time
4. Use auto trader controls to start/stop automatic trading

## 🔍 Monitoring

### Railway Dashboard

- **Logs**: Real-time application logs
- **Metrics**: CPU, memory usage
- **Deployments**: Track deployment history
- **Variables**: Manage environment variables

### Trading Logs

- **Auto Trading Log**: `auto_trading_log.json`
- **Portfolio Data**: `paper_trade_data.json`
- **API Logs**: Available in Railway dashboard

## 🛡️ Security

- **Paper Trading Only**: No real money involved
- **Environment Variables**: Secure API key storage
- **CORS Protection**: Configured for frontend access
- **Input Validation**: All API inputs validated

## 🐛 Troubleshooting

### Common Issues

1. **API Key Issues**
   - Verify `GROQ_API_KEY` is set correctly
   - Check Groq API quota and limits

2. **Deployment Issues**
   - Run `python test_deployment.py` to check setup
   - Verify all required files are present
   - Check Railway logs for errors

3. **Trading Issues**
   - Check market data availability
   - Verify technical indicators are calculated
   - Review auto trader logs

### Getting Help

- Check Railway logs in dashboard
- Test endpoints with curl commands
- Verify environment variables are set
- Review the deployment guide

## 📝 License

This project is for educational purposes. Use at your own risk for actual trading.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review Railway deployment logs
- Test with the provided scripts

---

**Happy Trading! 🚀📈** 