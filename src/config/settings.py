"""Application configuration settings"""

import os
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class AppConfig:
    """Application configuration class"""
    
    # Basic app settings
    APP_TITLE: str = os.getenv("APP_TITLE", "FinanceFlow")
    APP_SUBTITLE: str = "Professional Financial Data Analysis Platform"
    DEFAULT_TICKERS: str = os.getenv("DEFAULT_TICKERS", "AAPL,MSFT,GOOGL")
    CACHE_TTL: int = int(os.getenv("CACHE_TTL", "3600"))
    
    # Available options
    AVAILABLE_PERIODS: List[str] = ["1mo", "3mo", "6mo", "1y", "2y", "5y", "max"]
    AVAILABLE_METRICS: List[str] = ["Close", "Volume", "Open", "High", "Low"]
    AVAILABLE_INDICATORS: List[str] = ["SMA", "Bollinger Bands", "RSI"]
    
    # Chart configuration
    CHART_HEIGHT: int = int(os.getenv("CHART_HEIGHT", "600"))
    CHART_TEMPLATE: str = os.getenv("CHART_TEMPLATE", "plotly_white")
    
    # Color scheme
    PRIMARY_COLOR: str = os.getenv("PRIMARY_COLOR", "#1f77b4")
    SECONDARY_COLOR: str = os.getenv("SECONDARY_COLOR", "#ff7f0e")
    SUCCESS_COLOR: str = os.getenv("SUCCESS_COLOR", "#2ca02c")
    DANGER_COLOR: str = os.getenv("DANGER_COLOR", "#d62728")
    
    # Technical indicator defaults
    DEFAULT_SMA_WINDOW: int = 20
    DEFAULT_RSI_WINDOW: int = 14
    DEFAULT_BB_WINDOW: int = 20
    
    # Performance settings
    MAX_TICKERS: int = 10
    MAX_CACHE_SIZE: int = 100
    
    @classmethod
    def get_color_palette(cls) -> dict:
        """Get color palette for charts"""
        return {
            'primary': cls.PRIMARY_COLOR,
            'secondary': cls.SECONDARY_COLOR,
            'success': cls.SUCCESS_COLOR,
            'danger': cls.DANGER_COLOR,
            'info': '#17a2b8',
            'warning': '#ffc107'
        }
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate configuration settings"""
        try:
            # Check required settings
            if not cls.APP_TITLE:
                return False
            
            if not cls.DEFAULT_TICKERS:
                return False
            
            if cls.CACHE_TTL <= 0:
                return False
            
            return True
        except:
            return False
