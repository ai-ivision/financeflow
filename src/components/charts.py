"""
Chart creation functionality
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import streamlit as st
from config.settings import AppConfig
import logging

logger = logging.getLogger(__name__)

class ChartBuilder:
    """Build interactive charts for financial data"""
    
    def __init__(self):
        self.template = AppConfig.CHART_TEMPLATE
        self.height = AppConfig.CHART_HEIGHT
    
    def create_price_chart(self, data: pd.DataFrame, ticker: str, metrics: list, indicators: list) -> go.Figure:
        """
        Create main price chart with indicators
        
        Args:
            data: Stock data
            ticker: Stock symbol
            metrics: List of metrics to plot
            indicators: List of indicators to plot
        
        Returns:
            Plotly figure
        """
        try:
            # Create subplots
            has_volume = "Volume" in metrics
            fig = make_subplots(
                rows=2 if has_volume else 1,
                cols=1,
                shared_xaxes=True,
                vertical_spacing=0.05,
                subplot_titles=[f'{ticker} Price Analysis', 'Volume'] if has_volume else [f'{ticker} Price Analysis'],
                row_heights=[0.7, 0.3] if has_volume else [1.0]
            )
            
            # Add price metrics
            for metric in metrics:
                if metric in data.columns and metric != "Volume":
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data[metric],
                            name=metric,
                            line=dict(width=2)
                        ),
                        row=1, col=1
                    )
            
            # Add technical indicators
            self._add_indicators_to_chart(fig, data, indicators)
            
            # Add volume if selected
            if has_volume and "Volume" in data.columns:
                fig.add_trace(
                    go.Bar(
                        x=data.index,
                        y=data["Volume"],
                        name="Volume",
                        marker_color='rgba(50,150,50,0.3)',
                        showlegend=False
                    ),
                    row=2, col=1
                )
            
            # Update layout
            fig.update_layout(
                title=f'{ticker} Financial Analysis',
                template=self.template,
                height=self.height,
                hovermode='x unified',
                showlegend=True,
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1
                )
            )
            
            # Update axes
            fig.update_xaxes(title_text="Date", row=2 if has_volume else 1, col=1)
            fig.update_yaxes(title_text="Price ($)", row=1, col=1)
            if has_volume:
                fig.update_yaxes(title_text="Volume", row=2, col=1)
            
            return fig
            
        except Exception as e:
            logger.error(f"Error creating price chart: {str(e)}")
            # Return empty figure on error
            return go.Figure()
    
    def _add_indicators_to_chart(self, fig: go.Figure, data: pd.DataFrame, indicators: list):
        """Add technical indicators to the chart"""
        try:
            if "SMA" in indicators and "SMA" in data.columns:
                fig.add_trace(
                    go.Scatter(
                        x=data.index,
                        y=data["SMA"],
                        name=f"SMA ({st.session_state.get('sma_window', 20)})",
                        line=dict(color='orange', dash='dash', width=2)
                    ),
                    row=1, col=1
                )
            
            if "Bollinger Bands" in indicators:
                if "BB_High" in data.columns and "BB_Low" in data.columns:
                    # Upper band
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data["BB_High"],
                            name="BB Upper",
                            line=dict(color='gray', dash='dot', width=1),
                            showlegend=False
                        ),
                        row=1, col=1
                    )
                    
                    # Lower band
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data["BB_Low"],
                            name="BB Lower",
                            line=dict(color='gray', dash='dot', width=1),
                            fill='tonexty',
                            fillcolor='rgba(128,128,128,0.1)',
                            showlegend=False
                        ),
                        row=1, col=1
                    )
                    
                    # Middle band
                    if "BB_Mid" in data.columns:
                        fig.add_trace(
                            go.Scatter(
                                x=data.index,
                                y=data["BB_Mid"],
                                name="BB Middle",
                                line=dict(color='gray', dash='dash', width=1)
                            ),
                            row=1, col=1
                        )
        
        except Exception as e:
            logger.error(f"Error adding indicators to chart: {str(e)}")
    
    def create_rsi_chart(self, data: pd.DataFrame) -> go.Figure:
        """Create RSI chart"""
        try:
            fig = go.Figure()
            
            if "RSI" in data.columns:
                fig.add_trace(
                    go.Scatter(
                        x=data.index,
                        y=data["RSI"],
                        name="RSI",
                        line=dict(color='purple', width=2)
                    )
                )
                
                # Add overbought/oversold lines
                fig.add_hline(y=70, line_dash="dash", line_color="red", 
                             annotation_text="Overbought (70)")
                fig.add_hline(y=30, line_dash="dash", line_color="green", 
                             annotation_text="Oversold (30)")
                fig.add_hline(y=50, line_dash="dot", line_color="gray", 
                             annotation_text="Neutral (50)")
            
            fig.update_layout(
                title="RSI (Relative Strength Index)",
                template=self.template,
                height=300,
                yaxis_title="RSI",
                xaxis_title="Date",
                showlegend=False
            )
            
            return fig
            
        except Exception as e:
            logger.error(f"Error creating RSI chart: {str(e)}")
            return go.Figure()
    
    def create_volume_chart(self, data: pd.DataFrame) -> go.Figure:
        """Create volume chart"""
        try:
            fig = go.Figure()
            
            if "Volume" in data.columns:
                fig.add_trace(
                    go.Bar(
                        x=data.index,
                        y=data["Volume"],
                        name="Volume",
                        marker_color='rgba(50,150,50,0.6)'
                    )
                )
            
            fig.update_layout(
                title="Trading Volume",
                template=self.template,
                height=300,
                yaxis_title="Volume",
                xaxis_title="Date",
                showlegend=False
            )
            
            return fig
            
        except Exception as e:
            logger.error(f"Error creating volume chart: {str(e)}")
            return go.Figure()
