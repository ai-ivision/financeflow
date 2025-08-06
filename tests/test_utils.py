"""Tests for technical indicators"""

import pytest
import pandas as pd
import numpy as np
import sys
from pathlib import Path

from src.components.indicators import TechnicalIndicators

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))


class TestTechnicalIndicators:
    """Test cases for TechnicalIndicators class"""
    
    def setup_method(self):
        """Setup test cases"""
        self.indicators = TechnicalIndicators()
        
        # Create sample data
        dates = pd.date_range('2023-01-01', periods=50)
        prices = np.random.randn(50).cumsum() + 100
        
        self.sample_data = pd.DataFrame({
            'Close': prices,
            'Volume': np.random.randint(1000, 10000, 50),
            'Open': prices + np.random.randn(50) * 0.5,
            'High': prices + np.random.rand(50) * 2,
            'Low': prices - np.random.rand(50) * 2
        }, index=dates)
    
    def test_add_sma(self):
        """Test SMA calculation"""
        result = self.indicators.add_sma(self.sample_data.copy(), window=20)
        
        assert 'SMA_20' in result.columns
        assert 'SMA' in result.columns
        assert not result['SMA'].isnull().all()
    
    def test_add_bollinger_bands(self):
        """Test Bollinger Bands calculation"""
        result = self.indicators.add_bollinger_bands(self.sample_data.copy(), window=20)
        
        assert 'BB_High' in result.columns
        assert 'BB_Low' in result.columns
        assert 'BB_Mid' in result.columns
        
        # BB_High should be >= BB_Low
        assert (result['BB_High'] >= result['BB_Low']).all()
    
    def test_add_rsi(self):
        """Test RSI calculation"""
        result = self.indicators.add_rsi(self.sample_data.copy(), window=14)
        
        assert 'RSI' in result.columns
        
        # RSI should be between 0 and 100
        rsi_values = result['RSI'].dropna()
        assert (rsi_values >= 0).all()
        assert (rsi_values <= 100).all()
    
    def test_add_indicators_multiple(self):
        """Test adding multiple indicators"""
        indicators_list = ['SMA', 'Bollinger Bands', 'RSI']
        result = self.indicators.add_indicators(self.sample_data.copy(), indicators_list)
        
        assert 'SMA' in result.columns
        assert 'BB_High' in result.columns
        assert 'BB_Low' in result.columns
        assert 'RSI' in result.columns
    
    def test_add_indicators_empty_data(self):
        """Test handling of empty data"""
        empty_data = pd.DataFrame()
        result = self.indicators.add_indicators(empty_data, ['SMA'])
        
        assert result.empty
    
    def test_add_macd(self):
        """Test MACD calculation"""
        result = self.indicators.add_macd(self.sample_data.copy())
        
        assert 'MACD' in result.columns
        assert 'MACD_Signal' in result.columns
        assert 'MACD_Histogram' in result.columns
    
    def test_add_volume_sma(self):
        """Test Volume SMA calculation"""
        result = self.indicators.add_volume_sma(self.sample_data.copy(), window=10)
        
        assert 'Volume_SMA_10' in result.columns
        assert not result['Volume_SMA_10'].isnull().all()
