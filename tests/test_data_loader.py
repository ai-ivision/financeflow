"""Tests for data loader functionality"""

import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
import sys
from pathlib import Path

from src.components.data_loader import DataLoader

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))


class TestDataLoader:
    """Test cases for DataLoader class"""
    
    def setup_method(self):
        """Setup test cases"""
        self.data_loader = DataLoader()
    
    @patch('yfinance.Ticker')
    def test_fetch_stock_data_success(self, mock_ticker):
        """Test successful data fetching"""
        # Mock data
        mock_data = pd.DataFrame({
            'Close': [100, 101, 102],
            'Volume': [1000, 1100, 1200],
            'Open': [99, 100, 101],
            'High': [101, 102, 103],
            'Low': [98, 99, 100]
        }, index=pd.date_range('2023-01-01', periods=3))
        
        mock_ticker_instance = MagicMock()
        mock_ticker_instance.history.return_value = mock_data
        mock_ticker.return_value = mock_ticker_instance
        
        # Test
        result = self.data_loader.fetch_stock_data('AAPL', '1mo')
        
        # Assertions
        assert not result.empty
        assert 'Close' in result.columns
        mock_ticker.assert_called_once_with('AAPL')
        mock_ticker_instance.history.assert_called_once_with(period='1mo')
    
    @patch('yfinance.Ticker')
    def test_fetch_stock_data_empty_response(self, mock_ticker):
        """Test handling of empty data response"""
        mock_ticker_instance = MagicMock()
        mock_ticker_instance.history.return_value = pd.DataFrame()
        mock_ticker.return_value = mock_ticker_instance
        
        result = self.data_loader.fetch_stock_data('INVALID', '1mo')
        
        assert result.empty
    
    @patch('yfinance.Ticker')
    def test_fetch_stock_data_exception(self, mock_ticker):
        """Test handling of exceptions during data fetching"""
        mock_ticker.side_effect = Exception("Network error")
        
        result = self.data_loader.fetch_stock_data('AAPL', '1mo')
        
        assert result.empty
    
    def test_validate_ticker_valid(self):
        """Test ticker validation with valid ticker"""
        with patch('yfinance.Ticker') as mock_ticker:
            mock_ticker_instance = MagicMock()
            mock_ticker_instance.info = {'symbol': 'AAPL'}
            mock_ticker.return_value = mock_ticker_instance
            
            result = self.data_loader.validate_ticker('AAPL')
            assert result is True
    
    def test_validate_ticker_invalid(self):
        """Test ticker validation with invalid ticker"""
        with patch('yfinance.Ticker') as mock_ticker:
            mock_ticker_instance = MagicMock()
            mock_ticker_instance.info = {}
            mock_ticker.return_value = mock_ticker_instance
            
            result = self.data_loader.validate_ticker('INVALID')
            assert result is False
    
    @patch('yfinance.Ticker')
    def test_get_stock_info(self, mock_ticker):
        """Test getting stock information"""
        mock_info = {
            'longName': 'Apple Inc.',
            'sector': 'Technology',
            'industry': 'Consumer Electronics',
            'marketCap': 3000000000000,
            'trailingPE': 25.5,
            'dividendYield': 0.005
        }
        
        mock_ticker_instance = MagicMock()
        mock_ticker_instance.info = mock_info
        mock_ticker.return_value = mock_ticker_instance
        
        result = self.data_loader.get_stock_info('AAPL')
        
        assert result['name'] == 'Apple Inc.'
        assert result['sector'] == 'Technology'
        assert result['market_cap'] == 3000000000000
