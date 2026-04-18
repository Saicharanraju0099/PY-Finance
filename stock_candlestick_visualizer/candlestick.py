import datetime as dt
import yfinance as yf
import plotly.graph_objects as go

# 1. Define Time Frame
# For Indian stocks, ensure the dates are valid trading days
start = dt.datetime(2023, 1, 1)
end = dt.datetime.now()

# 2. Load Indian Stock Data
# Use '.NS' for National Stock Exchange (NSE) or '.BO' for Bombay Stock Exchange (BSE)
ticker = "RELIANCE.NS" 
data = yf.download(ticker, start=start, end=end)

# Flatten the MultiIndex columns
data.columns = data.columns.droplevel(1)

# Clean the data by removing any rows with NaN values and ensure numeric types
data = data.dropna()
data = data.astype(float)

# Reset index to have Date as a column for plotly
data.reset_index(inplace=True)

# 3. Create interactive candlestick chart with plotly
fig = go.Figure(data=[go.Candlestick(x=data['Date'],
                open=data['Open'],
                high=data['High'],
                low=data['Low'],
                close=data['Close'])])

# Update layout for better appearance
fig.update_layout(
    title=f"{ticker} Share Price (NSE) - Daily Candlesticks",
    xaxis_title="Date",
    yaxis_title="Price (INR)",
    xaxis_rangeslider_visible=False,  # Hide the range slider for cleaner look, but you can enable it if needed
    template="plotly_dark"  # Dark theme for better visibility
)

# Show the interactive plot
fig.show()

# Note: Hover over any candle to see OHLC values. Use zoom and pan tools in the plot for navigation.