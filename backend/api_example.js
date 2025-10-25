// Example of how to use the Trading Bot API from a frontend

// Base URL for the API
const API_BASE_URL = 'http://localhost:5000/api';

// Function to get a trading decision
async function getTradingDecision() {
    try {
        const response = await fetch(`${API_BASE_URL}/trade-decision`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({}) // No body needed for this endpoint
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error getting trading decision:', error);
        throw error;
    }
}

// Function to get market data
async function getMarketData() {
    try {
        const response = await fetch(`${API_BASE_URL}/market-data`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error getting market data:', error);
        throw error;
    }
}

// Function to check server health
async function checkHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error checking health:', error);
        throw error;
    }
}

// Example usage
async function example() {
    console.log('Checking server health...');
    try {
        const health = await checkHealth();
        console.log('Server status:', health);
    } catch (error) {
        console.error('Server is not responding');
        return;
    }

    console.log('\nGetting market data...');
    try {
        const marketData = await getMarketData();
        console.log('Market data:', marketData);
    } catch (error) {
        console.error('Failed to get market data');
    }

    console.log('\nGetting trading decision...');
    try {
        const decision = await getTradingDecision();
        console.log('Trading decision:', decision);
        
        // Display the decision in a user-friendly way
        console.log(`\n🤖 AI Perpetual Trading Decision:`);
        console.log(`Action: ${decision.action.toUpperCase()}`);
        console.log(`Entry Price: $${decision.entry_price}`);
        console.log(`Stop Loss: $${decision.stop_loss}`);
        console.log(`Target Price: $${decision.target_price}`);
        console.log(`Confidence: ${decision.confidence}%`);
        console.log(`Strategy: ${decision.strategy}`);
        console.log(`Reason: ${decision.reason}`);
        
        // Display perpetual trade info if available
        if (decision.paper_trade) {
            console.log(`\n📊 Perpetual Trade Details:`);
            if (decision.paper_trade.order_placed) {
                console.log(`Order ID: #${decision.paper_trade.order_id}`);
                console.log(`Quantity: ${decision.paper_trade.quantity} SOL`);
                console.log(`Leverage: ${decision.paper_trade.leverage}x`);
                console.log(`Position Value: $${decision.paper_trade.position_value}`);
                console.log(`Margin Used: $${decision.paper_trade.margin_used}`);
            } else {
                console.log(`No trade placed: ${decision.paper_trade.reason}`);
            }
        }
        
        console.log(`\n📊 Current Market Data:`);
        console.log(`Price: $${decision.market_data.current_price}`);
        console.log(`RSI: ${decision.market_data.rsi.toFixed(2)}`);
        console.log(`MACD: ${decision.market_data.macd.toFixed(6)}`);
        console.log(`Trend: ${decision.market_data.trend}`);
        
    } catch (error) {
        console.error('Failed to get trading decision');
    }
}

// Run the example if this file is executed directly
if (typeof window === 'undefined') {
    // Node.js environment
    example();
} else {
    // Browser environment - expose functions globally
    window.TradingBotAPI = {
        getTradingDecision,
        getMarketData,
        checkHealth,
        example
    };
    console.log('TradingBotAPI loaded. Use TradingBotAPI.example() to test.');
} 