import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class PaperTrade:
    def __init__(self, initial_balance: float = 10000.0, default_leverage: float = 10.0):
        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.positions = {}  # symbol -> {quantity, leverage, entry_price, margin_used}
        self.trades = []
        self.orders = []
        self.default_leverage = default_leverage
        self.data_file = "paper_trade_data.json"
        self.load_data()
    
    def load_data(self):
        """Load paper trading data from file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.balance = data.get('balance', self.initial_balance)
                    self.positions = data.get('positions', {})
                    self.trades = data.get('trades', [])
                    self.orders = data.get('orders', [])
        except Exception as e:
            print(f"Error loading paper trade data: {e}")
    
    def save_data(self):
        """Save paper trading data to file"""
        try:
            data = {
                'balance': self.balance,
                'positions': self.positions,
                'trades': self.trades,
                'orders': self.orders,
                'last_updated': datetime.now().isoformat()
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving paper trade data: {e}")
    
    def place_order(self, symbol: str, action: str, quantity: float, price: float, 
                   stop_loss: Optional[float] = None, target_price: Optional[float] = None, 
                   reason: str = "", leverage: Optional[float] = None):
        """Place a paper trade order for perpetual trading with leverage"""
        order_id = len(self.orders) + 1
        
        # Use default leverage if not specified
        if leverage is None:
            leverage = self.default_leverage
        
        # Calculate position value and required margin
        position_value = quantity * price
        required_margin = position_value / leverage
        
        order = {
            'id': order_id,
            'symbol': symbol,
            'action': action,
            'quantity': quantity,
            'price': price,
            'leverage': leverage,
            'position_value': position_value,
            'margin_used': required_margin,
            'stop_loss': stop_loss,
            'target_price': target_price,
            'reason': reason,
            'status': 'pending',
            'timestamp': datetime.now().isoformat()
        }
        
        # Perpetual trading logic with leverage
        if action == 'buy':  # Long position
            if required_margin > self.balance:
                order['status'] = 'failed'
                order['error'] = f'Insufficient margin. Required: ${required_margin:.2f}, Available: ${self.balance:.2f}'
                self.orders.append(order)
                self.save_data()
                return order
            
            # Execute leveraged long position
            self.balance -= required_margin
            if symbol in self.positions:
                # Add to existing position
                existing = self.positions[symbol]
                total_quantity = existing['quantity'] + quantity
                total_margin = existing['margin_used'] + required_margin
                avg_entry = ((existing['quantity'] * existing['entry_price']) + (quantity * price)) / total_quantity
                self.positions[symbol] = {
                    'quantity': total_quantity,
                    'leverage': leverage,
                    'entry_price': avg_entry,
                    'margin_used': total_margin
                }
            else:
                # New position
                self.positions[symbol] = {
                    'quantity': quantity,
                    'leverage': leverage,
                    'entry_price': price,
                    'margin_used': required_margin
                }
            
            order['status'] = 'executed'
            order['executed_at'] = datetime.now().isoformat()
            
        elif action == 'sell':  # Short position or close long
            current_position = self.positions.get(symbol)
            
            if current_position and current_position['quantity'] > 0:
                # Close long position
                if quantity > current_position['quantity']:
                    order['status'] = 'failed'
                    order['error'] = f'Insufficient long position. Required: {quantity}, Available: {current_position["quantity"]}'
                    self.orders.append(order)
                    self.save_data()
                    return order
                
                # Calculate P&L and return margin
                entry_price = current_position['entry_price']
                pnl = (price - entry_price) * quantity * leverage
                margin_returned = (quantity / current_position['quantity']) * current_position['margin_used']
                
                # Update position
                remaining_quantity = current_position['quantity'] - quantity
                if remaining_quantity <= 0:
                    del self.positions[symbol]
                else:
                    remaining_margin = current_position['margin_used'] - margin_returned
                    self.positions[symbol] = {
                        'quantity': remaining_quantity,
                        'leverage': current_position['leverage'],
                        'entry_price': current_position['entry_price'],
                        'margin_used': remaining_margin
                    }
                
                # Update balance
                self.balance += margin_returned + pnl
                order['status'] = 'executed'
                order['executed_at'] = datetime.now().isoformat()
                order['pnl'] = pnl
                
            else:
                # Open short position with leverage
                if required_margin > self.balance:
                    order['status'] = 'failed'
                    order['error'] = f'Insufficient margin for short. Required: ${required_margin:.2f}, Available: ${self.balance:.2f}'
                    self.orders.append(order)
                    self.save_data()
                    return order
                
                # Execute leveraged short position
                self.balance -= required_margin
                if symbol in self.positions:
                    # Add to existing short position
                    existing = self.positions[symbol]
                    total_quantity = abs(existing['quantity']) + quantity
                    total_margin = existing['margin_used'] + required_margin
                    avg_entry = ((abs(existing['quantity']) * existing['entry_price']) + (quantity * price)) / total_quantity
                    self.positions[symbol] = {
                        'quantity': -total_quantity,  # Negative for short
                        'leverage': leverage,
                        'entry_price': avg_entry,
                        'margin_used': total_margin
                    }
                else:
                    # New short position
                    self.positions[symbol] = {
                        'quantity': -quantity,  # Negative for short
                        'leverage': leverage,
                        'entry_price': price,
                        'margin_used': required_margin
                    }
                
                order['status'] = 'executed'
                order['executed_at'] = datetime.now().isoformat()
        
        # Record the trade
        if order['status'] == 'executed':
            position_type = 'long' if action == 'buy' else ('short' if self.positions.get(symbol, {}).get('quantity', 0) < 0 else 'close_long')
            trade = {
                'id': len(self.trades) + 1,
                'order_id': order_id,
                'symbol': symbol,
                'action': action,
                'quantity': quantity,
                'price': price,
                'leverage': leverage,
                'position_value': position_value,
                'margin_used': required_margin,
                'total_value': position_value,
                'timestamp': datetime.now().isoformat(),
                'reason': reason,
                'position_type': position_type,
                'pnl': order.get('pnl', 0)
            }
            self.trades.append(trade)
        
        self.orders.append(order)
        self.save_data()
        return order
    
    def get_portfolio_value(self, current_prices: Dict[str, float]) -> Dict:
        """Calculate current portfolio value for perpetual trading with leverage"""
        portfolio_value = self.balance
        
        # Calculate unrealized P&L for all positions (long and short)
        unrealized_pnl = 0
        position_details = {}
        long_positions = {}
        short_positions = {}
        
        for symbol, position_data in self.positions.items():
            if symbol in current_prices:
                current_price = current_prices[symbol]
                quantity = position_data['quantity']
                leverage = position_data['leverage']
                entry_price = position_data['entry_price']
                margin_used = position_data['margin_used']
                
                # Calculate position value and P&L
                if quantity > 0:  # Long position
                    position_value = quantity * current_price
                    pnl = (current_price - entry_price) * quantity * leverage
                    position_type = "Long"
                    long_positions[symbol] = {
                        'quantity': quantity,
                        'leverage': leverage,
                        'entry_price': entry_price,
                        'current_price': current_price,
                        'position_value': position_value,
                        'margin_used': margin_used,
                        'unrealized_pnl': pnl
                    }
                else:  # Short position
                    position_value = abs(quantity) * current_price
                    pnl = (entry_price - current_price) * abs(quantity) * leverage
                    position_type = "Short"
                    short_positions[symbol] = {
                        'quantity': abs(quantity),
                        'leverage': leverage,
                        'entry_price': entry_price,
                        'current_price': current_price,
                        'position_value': position_value,
                        'margin_used': margin_used,
                        'unrealized_pnl': pnl
                    }
                
                unrealized_pnl += pnl
                position_details[symbol] = {
                    'quantity': quantity,
                    'leverage': leverage,
                    'entry_price': entry_price,
                    'current_price': current_price,
                    'position_value': position_value,
                    'margin_used': margin_used,
                    'position_type': position_type,
                    'unrealized_pnl': pnl
                }
        
        # Calculate total portfolio value including unrealized P&L
        total_value = self.balance + unrealized_pnl
        
        return {
            'cash_balance': self.balance,
            'positions': self.positions.copy(),
            'position_details': position_details,
            'total_value': total_value,
            'unrealized_pnl': unrealized_pnl,
            'return_percentage': ((total_value - self.initial_balance) / self.initial_balance) * 100,
            'long_positions': long_positions,
            'short_positions': short_positions,
            'total_margin_used': sum(pos['margin_used'] for pos in self.positions.values()),
            'available_margin': self.balance,
            'margin_ratio': sum(pos['margin_used'] for pos in self.positions.values()) / self.balance if self.balance > 0 else 0
        }
    
    def get_trade_history(self, limit: int = 50) -> List[Dict]:
        """Get recent trade history"""
        return self.trades[-limit:] if self.trades else []
    
    def get_order_history(self, limit: int = 50) -> List[Dict]:
        """Get recent order history"""
        return self.orders[-limit:] if self.orders else []
    
    def reset_portfolio(self):
        """Reset portfolio to initial state"""
        self.balance = self.initial_balance
        self.positions = {}
        self.trades = []
        self.orders = []
        self.save_data()
    
    def get_statistics(self) -> Dict:
        """Get trading statistics"""
        if not self.trades:
            return {
                'total_trades': 0,
                'winning_trades': 0,
                'losing_trades': 0,
                'win_rate': 0,
                'total_pnl': 0
            }
        
        total_trades = len(self.trades)
        winning_trades = 0
        losing_trades = 0
        total_pnl = 0
        
        # Calculate P&L for each trade (simplified)
        for trade in self.trades:
            if trade['action'] == 'buy':
                # For buy trades, we'll calculate P&L when we have more data
                pass
            elif trade['action'] == 'sell':
                # For sell trades, calculate P&L based on average buy price
                pass
        
        return {
            'total_trades': total_trades,
            'winning_trades': winning_trades,
            'losing_trades': losing_trades,
            'win_rate': (winning_trades / total_trades * 100) if total_trades > 0 else 0,
            'total_pnl': total_pnl
        } 