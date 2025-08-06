"""
Financial metrics calculation
"""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

class MetricsCalculator:
    """Calculate financial performance metrics"""
    
    def __init__(self):
        self.risk_free_rate = 0.02  # 2% annual risk-free rate
    
    def calculate_all_metrics(self, data: pd.DataFrame) -> dict:
        """
        Calculate all performance metrics
        
        Args:
            data: Stock data DataFrame
        
        Returns:
            Dictionary with calculated metrics
        """
        try:
            if data.empty or "Close" not in data.columns:
                return self._empty_metrics()
            
            returns = data["Close"].pct_change().dropna()
            
            metrics = {
                'total_return': self.calculate_total_return(data["Close"]),
                'volatility': self.calculate_volatility(returns),
                'max_drawdown': self.calculate_max_drawdown(data["Close"]),
                'sharpe_ratio': self.calculate_sharpe_ratio(returns),
                'sortino_ratio': self.calculate_sortino_ratio(returns),
                'current_price': float(data["Close"].iloc[-1]),
                'price_change': self.calculate_price_change(data["Close"]),
                'volume_avg': float(data["Volume"].mean()) if "Volume" in data.columns else 0
            }
            
            return metrics
            
        except Exception as e:
            logger.error(f"Error calculating metrics: {str(e)}")
            return self._empty_metrics()
    
    def calculate_total_return(self, prices: pd.Series) -> float:
        """Calculate total return percentage"""
        try:
            if len(prices) < 2:
                return 0.0
            return ((prices.iloc[-1] / prices.iloc[0]) - 1) * 100
        except:
            return 0.0
    
    def calculate_volatility(self, returns: pd.Series) -> float:
        """Calculate annualized volatility"""
        try:
            return returns.std() * np.sqrt(252) * 100  # Annualized
        except:
            return 0.0
    
    def calculate_max_drawdown(self, prices: pd.Series) -> float:
        """Calculate maximum drawdown percentage"""
        try:
            peak = prices.cummax()
            drawdown = (prices - peak) / peak
            return drawdown.min() * 100
        except:
            return 0.0
    
    def calculate_sharpe_ratio(self, returns: pd.Series) -> float:
        """Calculate Sharpe ratio"""
        try:
            if returns.std() == 0:
                return 0.0
            
            excess_returns = returns.mean() * 252 - self.risk_free_rate
            volatility = returns.std() * np.sqrt(252)
            
            return excess_returns / volatility
        except:
            return 0.0
    
    def calculate_sortino_ratio(self, returns: pd.Series) -> float:
        """Calculate Sortino ratio"""
        try:
            downside_returns = returns[returns < 0]
            if len(downside_returns) == 0 or downside_returns.std() == 0:
                return 0.0
            
            excess_returns = returns.mean() * 252 - self.risk_free_rate
            downside_deviation = downside_returns.std() * np.sqrt(252)
            
            return excess_returns / downside_deviation
        except:
            return 0.0
    
    def calculate_price_change(self, prices: pd.Series) -> dict:
        """Calculate price change over different periods"""
        try:
            current = prices.iloc[-1]
            
            changes = {}
            
            # Daily change
            if len(prices) >= 2:
                changes['1d'] = ((current / prices.iloc[-2]) - 1) * 100
            
            # Weekly change (5 trading days)
            if len(prices) >= 6:
                changes['1w'] = ((current / prices.iloc[-6]) - 1) * 100
            
            # Monthly change (approx 22 trading days)
            if len(prices) >= 23:
                changes['1m'] = ((current / prices.iloc[-23]) - 1) * 100
            
            return changes
            
        except:
            return {}
    
    def calculate_beta(self, stock_returns: pd.Series, market_returns: pd.Series) -> float:
        """Calculate beta relative to market"""
        try:
            covariance = np.cov(stock_returns, market_returns)[0][1]
            market_variance = np.var(market_returns)
            
            if market_variance == 0:
                return 0.0
            
            return covariance / market_variance
        except:
            return 0.0
    
    def calculate_information_ratio(self, stock_returns: pd.Series, benchmark_returns: pd.Series) -> float:
        """Calculate information ratio"""
        try:
            excess_returns = stock_returns - benchmark_returns
            tracking_error = excess_returns.std()
            
            if tracking_error == 0:
                return 0.0
            
            return excess_returns.mean() / tracking_error
        except:
            return 0.0
    
    def _empty_metrics(self) -> dict:
        """Return empty metrics dictionary"""
        return {
            'total_return': 0.0,
            'volatility': 0.0,
            'max_drawdown': 0.0,
            'sharpe_ratio': 0.0,
            'sortino_ratio': 0.0,
            'current_price': 0.0,
            'price_change': {},
            'volume_avg': 0.0
        }
