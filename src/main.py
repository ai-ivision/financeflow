"""
FinanceFlow - Professional Financial Data Analysis Platform
Main Application Entry Point
"""

import streamlit as st
import logging
from pathlib import Path

# Add src to path for imports
import sys
sys.path.append(str(Path(__file__).parent))

from config.settings import AppConfig
from components.data_loader import DataLoader
from components.charts import ChartBuilder
from components.metrics import MetricsCalculator
from components.indicators import TechnicalIndicators

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main():
    """Main application entry point"""
    
    # Page configuration
    st.set_page_config(
        page_title=AppConfig.APP_TITLE,
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply clean white theme CSS
    st.markdown("""
    <style>
    .main {
        background-color: #ffffff !important;
    }
    
    .stApp {
        background-color: #ffffff !important;
    }
    
    h1 {
        color: #2c3e50 !important;
        font-weight: 300 !important;
        border-bottom: 1px solid #e8e9ea !important;
        padding-bottom: 1rem !important;
        margin-bottom: 2rem !important;
    }
    
    .welcome-container {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        border: 1px solid #e5e7eb;
        margin: 2rem 0;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }
    
    .welcome-title {
        font-size: 2.5rem;
        font-weight: 600;
        color: #1f2937;
        margin-bottom: 1rem;
    }
    
    .welcome-subtitle {
        font-size: 1.2rem;
        color: #6b7280;
        margin-bottom: 2rem;
        line-height: 1.6;
    }
    
    .feature-card {
        background-color: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .css-1d391kg {
        background-color: #ffffff !important;
        border-right: 1px solid #e8e9ea !important;
    }
    
    .stTextInput > div > div > input {
        background-color: #ffffff !important;
        border: 1px solid #d1d5db !important;
        border-radius: 6px !important;
        padding: 0.75rem !important;
    }
    
    .stButton > button {
        background-color: #3b82f6 !important;
        color: white !important;
        border: 1px solid #3b82f6 !important;
        border-radius: 6px !important;
        padding: 0.5rem 1rem !important;
        font-weight: 500 !important;
    }
    
    .stButton > button:hover {
        background-color: #2563eb !important;
        border-color: #2563eb !important;
    }
    
    [data-testid="metric-container"] {
        background-color: #ffffff !important;
        border: 1px solid #e5e7eb !important;
        padding: 1rem !important;
        border-radius: 8px !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05) !important;
    }
    
    .plotly-chart {
        background-color: #ffffff !important;
        border: 1px solid #e5e7eb !important;
        border-radius: 8px !important;
        padding: 1rem !important;
        margin: 1rem 0 !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05) !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.title(f"📈 {AppConfig.APP_TITLE}")
    st.markdown(AppConfig.APP_SUBTITLE)
    
    # Sidebar configuration
    has_tickers = configure_sidebar()
    
    # Main content - Show welcome or dashboard based on ticker input
    if has_tickers:
        display_dashboard()
    else:
        display_welcome_screen()

def configure_sidebar():
    """Configure sidebar with user inputs and return if tickers exist"""
    st.sidebar.header("📊 Dashboard Configuration")
    
    # Ticker input
    tickers_input = st.sidebar.text_input(
        "📍 Enter Stock Tickers", 
        placeholder="e.g., AAPL,MSFT,GOOGL",
        help="Enter stock symbols separated by commas"
    )
    
    # Process tickers
    tickers = [t.strip().upper() for t in tickers_input.split(',') if t.strip()]
    st.session_state.tickers = tickers
    
    # Only show other options if tickers are entered
    if tickers:
        st.sidebar.markdown("---")
        
        # Time period
        st.session_state.period = st.sidebar.selectbox(
            "📅 Time Period",
            AppConfig.AVAILABLE_PERIODS,
            index=3
        )
        
        # Metrics selection
        st.session_state.metrics = st.sidebar.multiselect(
            "📈 Price Metrics",
            AppConfig.AVAILABLE_METRICS,
            default=["Close"]
        )
        
        # Technical indicators
        st.session_state.indicators = st.sidebar.multiselect(
            "🔧 Technical Indicators",
            AppConfig.AVAILABLE_INDICATORS,
            default=["SMA"]
        )
        
        # Advanced options
        with st.sidebar.expander("⚙️ Advanced Options"):
            st.session_state.sma_window = st.slider("SMA Window", 5, 50, 20)
            st.session_state.rsi_window = st.slider("RSI Window", 5, 30, 14)
            st.session_state.bb_window = st.slider("Bollinger Bands Window", 10, 50, 20)
        
        return True
    
    else:
        # Show helpful tips in sidebar when no tickers entered
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 💡 Quick Start Tips")
        st.sidebar.info("""
        **Popular Tickers to Try:**
        - **AAPL** - Apple Inc.
        - **MSFT** - Microsoft
        - **GOOGL** - Alphabet/Google
        - **TSLA** - Tesla
        - **AMZN** - Amazon
        - **META** - Meta (Facebook)
        """)
        
        st.sidebar.markdown("### 📚 How to Use")
        st.sidebar.markdown("""
        1. Enter one or more stock symbols above
        2. Choose your time period
        3. Select metrics to analyze
        4. Add technical indicators
        5. View interactive charts and data
        """)
        
        return False

def display_welcome_screen():
    """Display attractive welcome screen with information"""
    
    # Main welcome container
    st.markdown(f"""
    <div class="welcome-container">
        <div class="welcome-title">
            📈 Welcome to {AppConfig.APP_TITLE}
        </div>
        <div class="welcome-subtitle">
            {AppConfig.APP_SUBTITLE}<br>
            Enter a stock ticker in the sidebar to get started with real-time financial data.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <h3>Interactive Charts</h3>
            <p>View real-time stock prices with interactive Plotly charts. Zoom, pan, and explore your data with ease.</p>
            <ul style="text-align: left; color: #6b7280;">
                <li>Price movements over time</li>
                <li>Volume analysis</li>
                <li>Multiple timeframes</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔧</div>
            <h3>Technical Indicators</h3>
            <p>Add professional technical analysis indicators to identify trends and trading opportunities.</p>
            <ul style="text-align: left; color: #6b7280;">
                <li>Simple Moving Averages (SMA)</li>
                <li>Bollinger Bands</li>
                <li>RSI (Relative Strength Index)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📈</div>
            <h3>Performance Metrics</h3>
            <p>Get comprehensive performance analysis with professional financial metrics.</p>
            <ul style="text-align: left; color: #6b7280;">
                <li>Total returns calculation</li>
                <li>Volatility analysis</li>
                <li>Risk-adjusted metrics</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Getting started section
    st.markdown("---")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 🚀 Getting Started")
        st.markdown("""
        **Step 1:** Enter a stock ticker symbol in the sidebar (e.g., `AAPL` for Apple)
        
        **Step 2:** Choose your analysis timeframe (1 month to 5+ years)
        
        **Step 3:** Select which price metrics you want to see
        
        **Step 4:** Add technical indicators for deeper analysis
        
        **Step 5:** Explore your interactive dashboard!
        """)
    
    with col2:
        st.markdown("### 📋 Popular Stock Symbols")
        
        # Create a nice table of popular stocks
        popular_stocks = {
            "Symbol": ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN", "META", "NVDA", "JPM"],
            "Company": [
                "Apple Inc.", "Microsoft Corp.", "Alphabet Inc.", "Tesla Inc.",
                "Amazon.com Inc.", "Meta Platforms", "NVIDIA Corp.", "JPMorgan Chase"
            ],
            "Sector": [
                "Technology", "Technology", "Technology", "Automotive",
                "E-commerce", "Social Media", "Technology", "Banking"
            ]
        }
        
        import pandas as pd
        df = pd.DataFrame(popular_stocks)
        st.dataframe(df, hide_index=True, use_container_width=True)
    
    # Call to action
    st.markdown("---")
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem; background-color: #f8f9fa; border-radius: 8px; border: 1px solid #e5e7eb;">
        <h3 style="color: #1f2937; margin-bottom: 1rem;">Ready to Start Analyzing?</h3>
        <p style="color: #6b7280; font-size: 1.1rem;">
            👈 Enter a stock ticker in the sidebar to begin your financial analysis with {AppConfig.APP_TITLE}!
        </p>
    </div>
    """, unsafe_allow_html=True)

def display_dashboard():
    """Display the main dashboard when tickers are entered"""
    try:
        data_loader = DataLoader()
        chart_builder = ChartBuilder()
        metrics_calc = MetricsCalculator()
        tech_indicators = TechnicalIndicators()
        
        # Show a success message
        st.success(f"📊 Analyzing {len(st.session_state.tickers)} stock(s): {', '.join(st.session_state.tickers)}")
        
        for ticker in st.session_state.tickers:
            if ticker:
                display_ticker_analysis(
                    ticker, data_loader, chart_builder, 
                    metrics_calc, tech_indicators
                )
                
    except Exception as e:
        logger.error(f"Dashboard error: {str(e)}")
        st.error(f"An error occurred: {str(e)}")

def display_ticker_analysis(ticker, data_loader, chart_builder, metrics_calc, tech_indicators):
    """Display analysis for a single ticker with company information"""
    
    # Create two columns for layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader(f"📊 {ticker} Analysis")
    
    # with col2:
    #     # Add a button to show/hide company info
    #     if st.button(f"ℹ️ Company Info", key=f"info_{ticker}"):
    #         st.session_state[f"show_info_{ticker}"] = not st.session_state.get(f"show_info_{ticker}", False)
    
    # Display company information if toggled
    # if st.session_state.get(f"show_info_{ticker}", False):
    #     display_company_info(ticker, data_loader)
    
    # Load data
    with st.spinner(f"Loading {ticker} data..."):
        data = data_loader.fetch_stock_data(ticker, st.session_state.period)
    
    if data.empty:
        st.warning(f"No data available for {ticker}")
        return
    
    # Add technical indicators
    data = tech_indicators.add_indicators(data, st.session_state.indicators)
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Charts", "📊 Metrics", "📋 Data", "⬇️ Export"])
    
    with tab1:
        # Main price chart
        fig = chart_builder.create_price_chart(
            data, ticker, st.session_state.metrics, st.session_state.indicators
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # RSI chart if selected
        if "RSI" in st.session_state.indicators:
            rsi_fig = chart_builder.create_rsi_chart(data)
            st.plotly_chart(rsi_fig, use_container_width=True)
    
    with tab2:
        display_performance_metrics(data, metrics_calc)
    
    with tab3:
        st.dataframe(data.tail(50), use_container_width=True)
    
    with tab4:
        create_export_options(data, ticker)
    
    st.divider()

# def display_company_info(ticker: str, data_loader: DataLoader):
    """Display comprehensive company information"""
    
    with st.spinner(f"Loading company information for {ticker}..."):
        info = data_loader.get_stock_info(ticker)
    
    # Company Overview Section
    st.markdown("### 🏢 Company Overview")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        **Company Name:** {info['name']}  
        **Symbol:** {info['symbol']}  
        **Exchange:** {info['exchange']}  
        **Currency:** {info['currency']}
        """)
    
    with col2:
        st.markdown(f"""
        **Sector:** {info['sector']}  
        **Industry:** {info['industry']}  
        **Country:** {info['country']}  
        **City:** {info['city']}
        """)
    
    with col3:
        st.markdown(f"""
        **Website:** {info['website']}  
        **Employees:** {info['employees']}  
        **Current Price:** {info['current_price']}  
        **Recommendation:** {info['recommendation']}
        """)
    
    # Financial Metrics Section
    st.markdown("### 💰 Financial Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Market Cap", info['market_cap'])
        st.metric("P/E Ratio", info['pe_ratio'])
    
    with col2:
        st.metric("Enterprise Value", info['enterprise_value'])
        st.metric("Forward P/E", info['forward_pe'])
    
    with col3:
        st.metric("Price to Book", info['price_to_book'])
        st.metric("Dividend Yield", info['dividend_yield'])
    
    with col4:
        st.metric("Beta", info['beta'])
        st.metric("Target Price", info['target_price'])
    
    # Trading Information
    st.markdown("### 📊 Trading Information")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Volume", info['volume'])
    
    with col2:
        st.metric("Avg Volume", info['avg_volume'])
    
    with col3:
        st.metric("52W High", info['fifty_two_week_high'])
    
    with col4:
        st.metric("52W Low", info['fifty_two_week_low'])
    
    # Business Summary
    if info['business_summary'] != 'N/A' and len(info['business_summary']) > 50:
        st.markdown("### 📋 Business Summary")
        
        # Truncate long summaries
        summary = info['business_summary']
        if len(summary) > 500:
            summary = summary[:500] + "..."
        
        st.markdown(f"*{summary}*")
    
    st.markdown("---")

def display_performance_metrics(data, metrics_calc):
    """Display performance metrics"""
    metrics = metrics_calc.calculate_all_metrics(data)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Return", f"{metrics['total_return']:.2f}%")
    with col2:
        st.metric("Annualized Volatility", f"{metrics['volatility']:.2f}%")
    with col3:
        st.metric("Max Drawdown", f"{metrics['max_drawdown']:.2f}%")
    with col4:
        st.metric("Sharpe Ratio", f"{metrics['sharpe_ratio']:.2f}")

def create_export_options(data, ticker):
    """Create data export options"""
    col1, col2 = st.columns(2)
    
    with col1:
        csv = data.to_csv()
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"{ticker}_data.csv",
            mime="text/csv"
        )
    
    with col2:
        json_data = data.to_json()
        st.download_button(
            label="📥 Download JSON",
            data=json_data,
            file_name=f"{ticker}_data.json",
            mime="application/json"
        )

if __name__ == "__main__":
    main()
