# Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

## Installation Methods

### Method 1: Local Installation

1. **Clone the repository**
```
git clone https://github.com/yourusername/financial-dashboard.git
cd financial-dashboard
```

2. **Create virtual environment** (recommended)
```
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```
pip install -r requirements.txt
```

4. **Run the application**
```
streamlit run src/main.py
```

### Method 2: Docker Installation

1. **Clone the repository**
```
git clone https://github.com/yourusername/financial-dashboard.git
cd financial-dashboard
```

2. **Build and run with Docker Compose**
```
docker-compose up --build
```

The application will be available at `http://localhost:8501`

### Method 3: Development Installation

For contributing or development:

1. **Clone and setup**
```
git clone https://github.com/yourusername/financial-dashboard.git
cd financial-dashboard
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

2. **Install in development mode**
```
pip install -e .
pip install -r requirements.txt
```

3. **Install development dependencies**
```
pip install pytest pytest-cov black flake8 isort
```

## Configuration

1. **Environment Variables**
```
cp .env.example .env
```

Edit `.env` file with your preferences:
```
APP_TITLE="My Financial Dashboard"
DEFAULT_TICKERS="AAPL,MSFT,GOOGL,TSLA"
CACHE_TTL=3600
```

## Verification

Test your installation:

```
# Run tests
pytest tests/

# Check code quality
flake8 src/
black --check src/
```

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure you're in the correct directory and virtual environment is activated

2. **Port Already in Use**: Change the port in the run command:
```
streamlit run src/main.py --server.port 8502
```

3. **Network Issues**: Some corporate networks may block financial data APIs. Try using a VPN or different network.

### Getting Help

- Check the [User Guide](user_guide.md)
- Open an issue on GitHub
- Check existing issues for solutions
```

### 28. **docs/user_guide.md**

````markdown
# User Guide

## Getting Started

The Financial Dashboard provides comprehensive stock analysis with interactive charts and technical indicators.

## Basic Usage

### 1. Selecting Stocks

Enter stock ticker symbols in the sidebar:
- Single stock: `AAPL`
- Multiple stocks: `AAPL,MSFT,GOOGL`
- Separate with commas, no spaces needed

### 2. Time Period Selection

Choose from available periods:
- `1mo` - 1 month
- `3mo` - 3 months  
- `6mo` - 6 months
- `1y` - 1 year
- `2y` - 2 years
- `5y` - 5 years
- `max` - Maximum available data

### 3. Metrics Selection

Select which price metrics to display:
- **Close**: Closing price (most common)
- **Volume**: Trading volume
- **Open**: Opening price
- **High**: Daily high price
- **Low**: Daily low price

### 4. Technical Indicators

Add technical analysis indicators:

#### Simple Moving Average (SMA)
- Shows price trend over specified period
- Adjustable window (5-50 days)
- Useful for identifying trends

#### Bollinger Bands
- Shows price volatility
- Upper and lower bands around moving average
- Helpful for identifying overbought/oversold conditions

#### RSI (Relative Strength Index)
- Momentum oscillator (0-100 scale)
- Values above 70: potentially overbought
- Values below 30: potentially oversold

## Advanced Features

### Performance Metrics

The dashboard automatically calculates:

- **Total Return**: Overall percentage gain/loss
- **Annualized Volatility**: Risk measurement
- **Maximum Drawdown**: Largest peak-to-trough decline
- **Sharpe Ratio**: Risk-adjusted return measure

### Data Export

Export your analysis data:
1. Go to the "Export" tab
2. Choose CSV or JSON format
3. Click download button

### Multi-Stock Comparison

Compare multiple stocks simultaneously:
1. Enter multiple tickers: `AAPL,MSFT,GOOGL`
2. Each stock gets its own analysis section
3. Compare performance metrics side-by-side

## Chart Interactions

### Plotly Chart Features

- **Zoom**: Click and drag to zoom into specific time periods
- **Hover**: Hover over data points for detailed information
- **Legend**: Click legend items to show/hide data series
- **Pan**: Hold Shift and drag to pan across the chart
- **Reset**: Double-click to reset zoom

### Chart Types

#### Price Charts
- Line charts for price metrics
- Bar charts for volume data
- Overlay technical indicators

#### RSI Charts
- Separate chart below main price chart
- Reference lines at 30, 50, and 70
- Color-coded for easy interpretation

## Tips and Best Practices

### For Beginners

1. **Start Simple**: Begin with Close price and SMA indicator
2. **Use Standard Periods**: 1y or 2y periods provide good context
3. **Focus on Major Stocks**: Use well-known tickers like AAPL, MSFT
4. **Learn Gradually**: Add one indicator at a time

### For Advanced Users

1. **Combine Indicators**: Use SMA + Bollinger Bands + RSI together
2. **Compare Sectors**: Analyze stocks from the same sector
3. **Export Data**: Download data for further analysis in Excel/Python
4. **Monitor Metrics**: Watch Sharpe ratio and max drawdown for risk assessment

### Analysis Workflow

1. **Select Stocks**: Choose 2-4 related stocks for comparison
2. **Set Time Frame**: Use 1-2 year period for trend analysis
3. **Add Indicators**: Start with SMA, add others as needed
4. **Analyze Performance**: Compare total returns and volatility
5. **Export Results**: Save data for record keeping

## Troubleshooting

### Common Issues

**No Data Displayed**
- Check ticker symbol spelling
- Verify ticker exists on Yahoo Finance
- Try a different time period

**Charts Not Loading**
- Refresh the browser page
- Check internet connection
- Clear browser cache

**Slow Performance**
- Reduce number of stocks analyzed
- Use shorter time periods
- Close unused browser tabs

### Data Limitations

- Data sourced from Yahoo Finance
- May have delays during market hours
- Some international stocks may have limited data
- Delisted stocks may not have recent data

## Keyboard Shortcuts

- `Ctrl + R`: Refresh the page
- `F11`: Toggle fullscreen mode
- `Ctrl + +/-`: Zoom in/out on charts

## Mobile Usage

The dashboard is responsive and works on mobile devices:
- Sidebar becomes collapsible menu
- Charts adapt to screen size
- Touch gestures work for chart interaction
```

### 29. **docs/api_reference.md**

````markdown
# API Reference

## Core Components

### DataLoader

Handles fetching financial data from various sources.

#### Methods

##### `fetch_stock_data(ticker: str, period: str) -> pd.DataFrame`

Fetch historical stock data.

**Parameters:**
- `ticker` (str): Stock symbol (e.g., 'AAPL')
- `period` (str): Time period ('1mo', '3mo', '6mo', '1y', '2y', '5y', 'max')

**Returns:**
- `pd.DataFrame`: Stock data with columns [Close, Volume, Open, High, Low]

**Example:**
```
loader = DataLoader()
data = loader.fetch_stock_data('AAPL', '1y')
```

##### `get_stock_info(ticker: str) -> dict`

Get basic stock information.

**Parameters:**
- `ticker` (str): Stock symbol

**Returns:**
- `dict`: Stock information including name, sector, market cap, etc.

##### `validate_ticker(ticker: str) -> bool`

Validate if ticker symbol exists.

**Parameters:**
- `ticker` (str): Stock symbol to validate

**Returns:**
- `bool`: True if ticker is valid

### TechnicalIndicators

Calculate technical analysis indicators.

#### Methods

##### `add_indicators(data: pd.DataFrame, indicators: list) -> pd.DataFrame`

Add multiple technical indicators to stock data.

**Parameters:**
- `data` (pd.DataFrame): Stock data
- `indicators` (list): List of indicator names

**Returns:**
- `pd.DataFrame`: Data with added indicator columns

##### `add_sma(data: pd.DataFrame, window: int = 20) -> pd.DataFrame`

Add Simple Moving Average.

**Parameters:**
- `data` (pd.DataFrame): Stock data
- `window` (int): SMA period (default: 20)

**Returns:**
- `pd.DataFrame`: Data with SMA column

##### `add_bollinger_bands(data: pd.DataFrame, window: int = 20, window_dev: int = 2) -> pd.DataFrame`

Add Bollinger Bands.

**Parameters:**
- `data` (pd.DataFrame): Stock data
- `window` (int): Period for calculation (default: 20)
- `window_dev` (int): Standard deviations (default: 2)

**Returns:**
- `pd.DataFrame`: Data with BB_High, BB_Low, BB_Mid columns

##### `add_rsi(data: pd.DataFrame, window: int = 14) -> pd.DataFrame`

Add Relative Strength Index.

**Parameters:**
- `data` (pd.DataFrame): Stock data
- `window` (int): RSI period (default: 14)

**Returns:**
- `pd.DataFrame`: Data with RSI column

### MetricsCalculator

Calculate financial performance metrics.

#### Methods

##### `calculate_all_metrics(data: pd.DataFrame) -> dict`

Calculate comprehensive performance metrics.

**Parameters:**
- `data` (pd.DataFrame): Stock data

**Returns:**
- `dict`: Dictionary with calculated metrics

**Metrics Included:**
- `total_return`: Total percentage return
- `volatility`: Annualized volatility
- `max_drawdown`: Maximum drawdown percentage
- `sharpe_ratio`: Risk-adjusted return measure
- `current_price`: Latest closing price
- `price_change`: Price changes over different periods

##### `calculate_total_return(prices: pd.Series) -> float`

Calculate total return percentage.

##### `calculate_volatility(returns: pd.Series) -> float`

Calculate annualized volatility.

##### `calculate_max_drawdown(prices: pd.Series) -> float`

Calculate maximum drawdown percentage.

##### `calculate_sharpe_ratio(returns: pd.Series) -> float`

Calculate Sharpe ratio.

### ChartBuilder

Create interactive charts using Plotly.

#### Methods

##### `create_price_chart(data: pd.DataFrame, ticker: str, metrics: list, indicators: list) -> go.Figure`

Create main price chart with indicators.

**Parameters:**
- `data` (pd.DataFrame): Stock data
- `ticker` (str): Stock symbol for title
- `metrics` (list): Price metrics to display
- `indicators` (list): Technical indicators to overlay

**Returns:**
- `go.Figure`: Plotly figure object

##### `create_rsi_chart(data: pd.DataFrame) -> go.Figure`

Create RSI oscillator chart.

**Parameters:**
- `data` (pd.DataFrame): Stock data with RSI column

**Returns:**
- `go.Figure`: Plotly figure for RSI

## Utility Functions

### helpers.py

#### `format_number(num: float, precision: int = 2) -> str`

Format numbers with appropriate suffixes (K, M, B, T).

#### `validate_ticker_format(ticker: str) -> bool`

Validate ticker symbol format.

#### `parse_tickers(ticker_input: str) -> list`

Parse comma-separated ticker input.

#### `format_currency(amount: float, currency: str = "$") -> str`

Format currency values with appropriate precision.

### validators.py

#### `DataValidator.validate_stock_data(data: pd.DataFrame) -> dict`

Comprehensive validation of stock data.

**Returns:**
```
{
    'is_valid': bool,
    'errors': list,
    'warnings': list,
    'info': dict
}
```

#### `DataValidator.validate_ticker_list(tickers: list) -> dict`

Validate list of ticker symbols.

## Configuration

### AppConfig

Application configuration class with settings.

#### Attributes

- `APP_TITLE`: Application title
- `DEFAULT_TICKERS`: Default ticker symbols
- `CACHE_TTL`: Cache time-to-live in seconds
- `AVAILABLE_PERIODS`: List of valid time periods
- `AVAILABLE_METRICS`: List of available price metrics
- `AVAILABLE_INDICATORS`: List of technical indicators
- `CHART_HEIGHT`: Default chart height
- `CHART_TEMPLATE`: Plotly template name

## Error Handling

All methods include comprehensive error handling:

- Invalid inputs return empty DataFrames or default values
- Errors are logged using Python's logging module
- User-friendly error messages in Streamlit interface

## Data Formats

### Stock Data DataFrame

Expected format for stock data:

```
pd.DataFrame(
    {
        'Close': float,     # Closing price
        'Volume': int,      # Trading volume
        'Open': float,      # Opening price
        'High': float,      # Daily high
        'Low': float        # Daily low
    },
    index=pd.DatetimeIndex  # Date index
)
```

### Metrics Dictionary

Format for performance metrics:

```
{
    'total_return': float,      # Percentage
    'volatility': float,        # Annualized percentage
    'max_drawdown': float,      # Percentage
    'sharpe_ratio': float,      # Ratio
    'current_price': float,     # Currency
    'price_change': {           # Percentage changes
        '1d': float,
        '1w': float,
        '1m': float
    },
    'volume_avg': float         # Average volume
}
```

## Examples

### Basic Usage

```
from components.data_loader import DataLoader
from components.indicators import TechnicalIndicators
from components.metrics import MetricsCalculator

# Load data
loader = DataLoader()
data = loader.fetch_stock_data('AAPL', '1y')

# Add indicators
indicators = TechnicalIndicators()
data = indicators.add_indicators(data, ['SMA', 'RSI'])

# Calculate metrics
metrics_calc = MetricsCalculator()
metrics = metrics_calc.calculate_all_metrics(data)

print(f"Total Return: {metrics['total_return']:.2f}%")
```

### Advanced Usage

```
# Multiple stocks analysis
tickers = ['AAPL', 'MSFT', 'GOOGL']
results = {}

for ticker in tickers:
    data = loader.fetch_stock_data(ticker, '2y')
    data = indicators.add_indicators(data, ['SMA', 'Bollinger Bands', 'RSI'])
    results[ticker] = metrics_calc.calculate_all_metrics(data)

# Compare Sharpe ratios
for ticker, metrics in results.items():
    print(f"{ticker}: {metrics['sharpe_ratio']:.2f}")
```
```

### 30. **assets/styles/custom.css**

```css
/* Custom CSS for Financial Dashboard */

/* Main container styling */
.main > div {
    padding-top: 2rem;
}

/* Header styling */
h1 {
    color: #1f77b4;
    border-bottom: 2px solid #1f77b4;
    padding-bottom: 0.5rem;
    margin-bottom: 1.5rem;
}

/* Sidebar styling */
.css-1d391kg {
    background-color: #f8f9fa;
}

.css-1lcbmhc {
    background-color: #ffffff;
    border-radius: 8px;
    padding: 1rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

/* Metric cards */
.metric-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1rem;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin: 0.5rem 0;
}

.metric-value {
    font-size: 2rem;
    font-weight: bold;
    margin: 0.5rem 0;
}

.metric-label {
    font-size: 0.9rem;
    opacity: 0.9;
}

/* Chart containers */
.plotly-chart {
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    margin: 1rem 0;
}

/* Button styling */
.stButton > button {
    background: linear-gradient(90deg, #1f77b4, #17a2b8);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 0.5rem 1.5rem;
    font-weight: 500;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #17a2b8, #1f77b4);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

/* Download button styling */
.stDownloadButton > button {
    background: linear-gradient(90deg, #28a745, #20c997);
    color: white;
    border: none;
    border-radius: 20px;
    padding: 0.4rem 1.2rem;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    background-color: #f8f9fa;
    border-radius: 8px 8px 0 0;
    color: #495057;
    transition: all 0.3s ease;
}

.stTabs [aria-selected="true"] {
    background-color: #1f77b4;
    color: white;
}

/* Info boxes */
.stInfo {
    background: linear-gradient(135deg, #e3f2fd, #f3e5f5);
    border-left: 4px solid #1f77b4;
    border-radius: 8px;
    padding: 1rem;
}

.stWarning {
    background: linear-gradient(135deg, #fff3e0, #fce4ec);
    border-left: 4px solid #ff9800;
    border-radius: 8px;
    padding: 1rem;
}

.stError {
    background: linear-gradient(135deg, #ffebee, #fce4ec);
    border-left: 4px solid #f44336;
    border-radius: 8px;
    padding: 1rem;
}

.stSuccess {
    background: linear-gradient(135deg, #e8f5e8, #f3e5f5);
    border-left: 4px solid #4caf50;
    border-radius: 8px;
    padding: 1rem;
}

/* Dataframe styling */
.dataframe {
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* Selectbox styling */
.stSelectbox > div > div {
    border-radius: 8px;
    border: 2px solid #e9ecef;
    transition: border-color 0.3s ease;
}

.stSelectbox > div > div:focus-within {
    border-color: #1f77b4;
    box-shadow: 0 0 0 0.2rem rgba(31, 119, 180, 0.25);
}

/* Text input styling */
.stTextInput > div > div > input {
    border-radius: 8px;
    border: 2px solid #e9ecef;
    transition: border-color 0.3s ease;
}

.stTextInput > div > div > input:focus {
    border-color: #1f77b4;
    box-shadow: 0 0 0 0.2rem rgba(31, 119, 180, 0.25);
}

/* Slider styling */
.stSlider > div > div > div > div {
    background: linear-gradient(90deg, #1f77b4, #17a2b8);
}

/* Multiselect styling */
.stMultiSelect div[data-baseweb="select"] {
    border-radius: 8px;
    border: 2px solid #e9ecef;
}

/* Footer styling */
.footer {
    text-align: center;
    padding: 2rem 0;
    color: #6c757d;
    border-top: 1px solid #e9ecef;
    margin-top: 3rem;
}

/* Loading spinner */
.stSpinner > div {
    border-color: #1f77b4 transparent transparent transparent;
}

/* Responsive design */
@media (max-width: 768px) {
    .main > div {
        padding: 1rem 0.5rem;
    }
    
    h1 {
        font-size: 1.5rem;
    }
    
    .metric-value {
        font-size: 1.5rem;
    }
    
    .stButton > button {
        padding: 0.4rem 1rem;
        font-size: 0.9rem;
    }
}

/* Dark mode support */
@media (prefers-color-scheme: dark)
