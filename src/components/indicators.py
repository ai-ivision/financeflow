"""
Technical indicators calculation
"""

import pandas as pd
import numpy as np
from ta.volatility import BollingerBands
from ta.trend import SMAIndicator
from ta.momentum import RSIIndicator
import streamlit as st
import logging

logger = logging.getLogger(__name__)

class TechnicalIndicators:
    """Calculate technical indicators for financial data"""
    
    def __init__(self):
        pass
    
    def add_indicators(self, data: pd.DataFrame, indicators: list) -> pd.DataFrame:
        """
        Add selected technical indicators to the data
        
        Args:
            data: Stock data DataFrame
            indicators: List of indicators to add
        
        Returns:
            DataFrame with added indicators
        """
        if data.empty:
            return data
        
        data_copy = data.copy()
        
        try:
            if "SMA" in indicators:
                data_copy = self.add_sma(data_copy)
            
            if "Bollinger Bands" in indicators:
                data_copy = self.add_bollinger_bands(data_copy)
            
            if "RSI" in indicators:
                data_copy = self.add_rsi(data_copy)
            
            logger.info(f"Added indicators: {indicators}")
            return data_copy
            
        except Exception as e:
            logger.error(f"Error adding indicators: {str(e)}")
            return data
    
    def add_sma(self, data: pd.DataFrame, window: int = None) -> pd.DataFrame:
        """Add Simple Moving Average"""
        if window is None:
            window = st.session_state.get('sma_window', 20)
        
        try:
            sma = SMAIndicator(close=data["Close"], window=window)
            data[f"SMA_{window}"] = sma.sma_indicator()
            data["SMA"] = data[f"SMA_{window}"]  # Alias for consistency
            return data
        except Exception as e:
            logger.error(f"Error calculating SMA: {str(e)}")
            return data
    
    def add_bollinger_bands(self, data: pd.DataFrame, window: int = None, window_dev: int = 2) -> pd.DataFrame:
        """Add Bollinger Bands"""
        if window is None:
            window = st.session_state.get('bb_window', 20)
        
        try:
            bb = BollingerBands(close=data["Close"], window=window, window_dev=window_dev)
            data["BB_High"] = bb.bollinger_hband()
            data["BB_Low"] = bb.bollinger_lband()
            data["BB_Mid"] = bb.bollinger_mavg()
            return data
        except Exception as e:
            logger.error(f"Error calculating Bollinger Bands: {str(e)}")
            return data
    
    def add_rsi(self, data: pd.DataFrame, window: int = None) -> pd.DataFrame:
        """Add Relative Strength Index"""
        if window is None:
            window = st.session_state.get('rsi_window', 14)
        
        try:
            rsi = RSIIndicator(close=data["Close"], window=window)
            data["RSI"] = rsi.rsi()
            return data
        except Exception as e:
            logger.error(f"Error calculating RSI: {str(e)}")
            return data
    
    def add_macd(self, data: pd.DataFrame, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
        """Add MACD indicator"""
        try:
            exp1 = data["Close"].ewm(span=fast).mean()
            exp2 = data["Close"].ewm(span=slow).mean()
            data["MACD"] = exp1 - exp2
            data["MACD_Signal"] = data["MACD"].ewm(span=signal).mean()
            data["MACD_Histogram"] = data["MACD"] - data["MACD_Signal"]
            return data
        except Exception as e:
            logger.error(f"Error calculating MACD: {str(e)}")
            return data
    
    def add_volume_sma(self, data: pd.DataFrame, window: int = 20) -> pd.DataFrame:
        """Add Volume Simple Moving Average"""
        try:
            data[f"Volume_SMA_{window}"] = data["Volume"].rolling(window=window).mean()
            return data
        except Exception as e:
            logger.error(f"Error calculating Volume SMA: {str(e)}")
            return data
