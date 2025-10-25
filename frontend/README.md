# Crypto Perpetual Trading Bot Frontend

A modern React frontend for the AI-powered crypto perpetual trading bot that connects to the Flask backend.

## Features

- 🤖 **AI Perpetual Trading Decisions** - Get real-time leveraged trading recommendations
- 📊 **Market Data Display** - View current prices and technical indicators
- 💰 **Portfolio Management** - Track long/short positions with leverage and margin
- 📈 **Position Tracking** - Real-time P&L calculations for leveraged positions
- 🎨 **Modern UI** - Clean, responsive design with smooth animations
- ⚡ **Loading States** - Visual feedback during API calls
- 📱 **Mobile Responsive** - Works perfectly on all devices

## Quick Start

### Prerequisites

Make sure your Flask backend is running on `http://localhost:5000`

### Installation

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm start
```

3. Open [http://localhost:3000](http://localhost:3000) in your browser

## Usage

1. **Click "Get Trade Decision"** - This will fetch the latest SOL/USDT perpetual data and get an AI recommendation
2. **View the Results** - The decision card shows:
   - Trading action (Buy/Sell/Hold) for perpetual positions
   - Entry price, stop loss, and target price
   - AI reasoning for the decision
   - Current market data (price, RSI, MACD, trend)
   - Perpetual trade details (leverage, margin used, position value)
3. **Monitor Portfolio** - Track your long and short positions with real-time P&L
4. **Auto Trading** - Start/stop automatic trading with opportunity-based decisions

## API Integration

The frontend connects to these backend endpoints:

- `POST /api/trade-decision` - Get AI trading decision
- `GET /api/market-data` - Get current market data
- `GET /api/health` - Health check

## Technologies Used

- **React 19** - Modern React with hooks
- **Axios** - HTTP client for API calls
- **CSS3** - Custom styling with modern design
- **Responsive Design** - Mobile-first approach

## Project Structure

```
src/
├── components/
│   ├── TradeBot.js      # Main trading bot component
│   └── TradeBot.css     # Component styles
├── App.js               # Main app component
├── App.css              # App-level styles
└── index.css            # Global styles
```

## Development

### Available Scripts

- `npm start` - Start development server
- `npm build` - Build for production
- `npm test` - Run tests
- `npm eject` - Eject from Create React App

### Customization

- **Styling**: Modify `TradeBot.css` for visual changes
- **API Endpoint**: Update the URL in `TradeBot.js` if needed
- **Components**: Add new components in the `components/` directory

## Troubleshooting

### Common Issues

1. **Backend Connection Error**
   - Ensure Flask backend is running on port 5000
   - Check CORS settings in backend

2. **API Key Issues**
   - Verify Groq API key is set in backend `.env` file
   - Check backend logs for authentication errors

3. **Styling Issues**
   - Clear browser cache
   - Check for CSS conflicts

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Use at your own risk for actual trading.
