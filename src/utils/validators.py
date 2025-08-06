"""Data validation utilities"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class DataValidator:
    """Validate financial data"""
    
    @staticmethod
    def validate_stock_data(data: pd.DataFrame) -> Dict[str, Any]:
        """
        Validate stock data DataFrame
        
        Args:
            data: Stock data DataFrame
        
        Returns:
            Dictionary with validation results
        """
        validation_result = {
            'is_valid': True,
            'errors': [],
            'warnings': [],
            'info': {}
        }
        
        try:
            # Check if DataFrame is empty
            if data.empty:
                validation_result['is_valid'] = False
                validation_result['errors'].append("DataFrame is empty")
                return validation_result
            
            # Check required columns
            required_columns = ['Close']
            missing_columns = [col for col in required_columns if col not in data.columns]
            if missing_columns:
                validation_result['is_valid'] = False
                validation_result['errors'].append(f"Missing required columns: {missing_columns}")
            
            # Check for null values in critical columns
            for col in ['Close', 'Volume', 'Open', 'High', 'Low']:
                if col in data.columns:
                    null_count = data[col].isnull().sum()
                    if null_count > 0:
                        validation_result['warnings'].append(f"{col} has {null_count} null values")
            
            # Check for negative prices
            price_columns = ['Close', 'Open', 'High', 'Low']
            for col in price_columns:
                if col in data.columns:
                    negative_count = (data[col] < 0).sum()
                    if negative_count > 0:
                        validation_result['warnings'].append(f"{col} has {negative_count} negative values")
            
            # Check for zero volumes
            if 'Volume' in data.columns:
                zero_volume_count = (data['Volume'] == 0).sum()
                if zero_volume_count > 0:
                    validation_result['warnings'].append(f"Volume has {zero_volume_count} zero values")
            
            # Check data consistency (High >= Low, etc.)
            if all(col in data.columns for col in ['High', 'Low', 'Open', 'Close']):
                inconsistent_high_low = (data['High'] < data['Low']).sum()
                if inconsistent_high_low > 0:
                    validation_result['errors'].append(f"{inconsistent_high_low} rows where High < Low")
            
            # Add info about the data
            validation_result['info'] = {
                'row_count': len(data),
                'column_count': len(data.columns),
                'date_range': {
                    'start': str(data.index.min()) if not data.index.empty else None,
                    'end': str(data.index.max()) if not data.index.empty else None
                },
                'columns': list(data.columns)
            }
            
        except Exception as e:
            validation_result['is_valid'] = False
            validation_result['errors'].append(f"Validation error: {str(e)}")
            logger.error(f"Data validation error: {str(e)}")
        
        return validation_result
    
    @staticmethod
    def validate_ticker_list(tickers: List[str]) -> Dict[str, Any]:
        """Validate list of ticker symbols"""
        validation_result = {
            'is_valid': True,
            'errors': [],
            'warnings': [],
            'valid_tickers': [],
            'invalid_tickers': []
        }
        
        try:
            if not tickers:
                validation_result['is_valid'] = False
                validation_result['errors'].append("No tickers provided")
                return validation_result
            
            for ticker in tickers:
                if not isinstance(ticker, str):
                    validation_result['invalid_tickers'].append(ticker)
                    continue
                
                ticker = ticker.strip().upper()
                
                # Basic format validation
                if len(ticker) < 1 or len(ticker) > 5:
                    validation_result['invalid_tickers'].append(ticker)
                elif not ticker.isalpha():
                    validation_result['invalid_tickers'].append(ticker)
                else:
                    validation_result['valid_tickers'].append(ticker)
            
            if validation_result['invalid_tickers']:
                validation_result['warnings'].append(
                    f"Invalid tickers found: {validation_result['invalid_tickers']}"
                )
            
            if not validation_result['valid_tickers']:
                validation_result['is_valid'] = False
                validation_result['errors'].append("No valid tickers found")
        
        except Exception as e:
            validation_result['is_valid'] = False
            validation_result['errors'].append(f"Ticker validation error: {str(e)}")
            logger.error(f"Ticker validation error: {str(e)}")
        
        return validation_result
    
    @staticmethod
    def validate_period(period: str) -> bool:
        """Validate time period format"""
        valid_periods = ["1mo", "3mo", "6mo", "1y", "2y", "5y", "max"]
        return period in valid_periods
    
    @staticmethod
    def check_data_quality(data: pd.DataFrame) -> Dict[str, float]:
        """Check data quality metrics"""
        quality_metrics = {}
        
        try:
            if data.empty:
                return quality_metrics
            
            # Calculate completeness for each column
            for col in data.columns:
                if data[col].dtype in [np.float64, np.int64]:
                    completeness = (data[col].count() / len(data)) * 100
                    quality_metrics[f"{col}_completeness"] = completeness
            
            # Calculate consistency metrics
            if 'Close' in data.columns:
                # Price volatility as quality indicator
                returns = data['Close'].pct_change().dropna()
                if len(returns) > 0:
                    quality_metrics['price_volatility'] = returns.std() * 100
            
        except Exception as e:
            logger.error(f"Data quality check error: {str(e)}")
        
        return quality_metrics
