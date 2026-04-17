import yfinance as yf
import pandas as pd
import datetime as dt
import numpy as np
import matplotlib.pyplot as plt

# 1. Setup Date Range
end_date = dt.datetime.now()
start_date = end_date - dt.timedelta(days=365) # Last 1 year

# 2. Define Indian Tickers
# Note: Always add .NS for NSE or .BO for BSE
indian_stocks = [
    'DSSL.NS',         
    'HDFCBANK.NS',     
    'HINDUNILVR.NS',   
    'NESTLEIND.NS'            
]

# 3. Download Data
df = yf.download(indian_stocks, start=start_date, end=end_date, threads=False)

# 4. Extract Close Prices
adj_close = df['Close']

# 5. Calculate Daily Log Returns
log_returns = np.log(adj_close / adj_close.shift(1))

# 6. Calculate Cumulative Returns (Growth of ₹1)
cumulative_returns = log_returns.cumsum().apply(np.exp)

# 7. Plotting for Visualization
cumulative_returns.plot(figsize=(12, 7))
plt.title("Performance of Selected Indian Stocks (Last 1 Year)")
plt.ylabel("Growth (Relative to Start)")
plt.grid(True)
plt.show()