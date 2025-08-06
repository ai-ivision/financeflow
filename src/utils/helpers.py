"""Helper functions for the application"""

import streamlit as st
import re
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def load_css():
    """Load custom CSS styles"""
    try:
        css_file = Path(__file__).parent.parent.parent / "assets" / "styles" / "custom.css"
        if css_file.exists():
            with open(css_file) as f:
                st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except Exception as e:
        logger.warning(f"Could not load custom CSS: {str(e)}")

def format_number(num: float, precision: int = 2) -> str:
    """Format numbers with appropriate suffixes"""
    try:
        if abs(num) >= 1e12:
            return f"{num/1e12:.{precision}f}T"
        elif abs(num) >= 1e9:
            return f"{num/1e9:.{precision}f}B"
        elif abs(num) >= 1e6:
            return f"{num/1e6:.{precision}f}M"
        elif abs(num) >= 1e3:
            return f"{num/1e3:.{precision}f}K"
        else:
            return f"{num:.{precision}f}"
    except:
        return str(num)

def validate_ticker_format(ticker: str) -> bool:
    """Validate ticker symbol format"""
    if not ticker:
        return False
    
    # Basic validation: 1-5 characters, alphanumeric
    pattern = r'^[A-Za-z]{1,5}$'
    return bool(re.match(pattern, ticker.strip()))

def parse_tickers(ticker_input: str) -> list:
    """Parse comma-separated ticker input"""
    if not ticker_input:
        return []
    
    tickers = []
    for ticker in ticker_input.split(','):
        ticker = ticker.strip().upper()
        if validate_ticker_format(ticker):
            tickers.append(ticker)
    
    return tickers

def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safely divide two numbers"""
    try:
        if denominator == 0:
            return default
        return numerator / denominator
    except:
        return default

def calculate_percentage_change(old_value: float, new_value: float) -> float:
    """Calculate percentage change between two values"""
    try:
        if old_value == 0:
            return 0.0
        return ((new_value - old_value) / old_value) * 100
    except:
        return 0.0

def format_currency(amount: float, currency: str = "$") -> str:
    """Format currency with appropriate precision"""
    try:
        if abs(amount) >= 1e9:
            return f"{currency}{amount/1e9:.2f}B"
        elif abs(amount) >= 1e6:
            return f"{currency}{amount/1e6:.2f}M"
        elif abs(amount) >= 1e3:
            return f"{currency}{amount/1e3:.2f}K"
        else:
            return f"{currency}{amount:.2f}"
    except:
        return f"{currency}0.00"

def get_color_for_value(value: float, positive_color: str = "green", negative_color: str = "red") -> str:
    """Get color based on positive/negative value"""
    return positive_color if value >= 0 else negative_color

def truncate_text(text: str, max_length: int = 50) -> str:
    """Truncate text to specified length"""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."
