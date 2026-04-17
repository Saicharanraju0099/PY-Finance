# Indian Stock Performance Analysis (Last 1 Year)

## Overview

This project analyzes the performance of selected Indian stocks over the past year using Python.
It visualizes how an initial investment of ₹1 grows over time for each stock.

---

## Technologies Used

* Python
* pandas
* numpy
* matplotlib
* yfinance

---

## Data Source

Stock data is fetched using the yfinance library from Yahoo Finance.

---

## Stocks Analyzed

* DSSL.NS
* HDFCBANK.NS
* HINDUNILVR.NS
* NESTLEIND.NS

(.NS indicates NSE-listed stocks)

---

## How the Code Works

### 1. Define Date Range

Fetches data for the last 1 year from today.

### 2. Download Stock Data

Uses `yf.download()` to get historical price data.

### 3. Extract Closing Prices

Focuses on the closing price of each stock.

### 4. Calculate Log Returns

Formula used:
log return = ln(current price / previous price)

This helps normalize returns and makes calculations more stable.

### 5. Compute Cumulative Returns

Converts log returns into growth of ₹1 investment:

cumulative return = exp(sum of log returns)

### 6. Plot Results

Displays a line chart showing stock performance over time.

---

## Output Interpretation

The graph shows how ₹1 invested in each stock changes over time.

### Key Observations

* NESTLEIND.NS
  Best performer with a stable upward trend. Ends above initial value.

* HINDUNILVR.NS
  Shows mid-year growth followed by decline. Ends slightly below start.

* HDFCBANK.NS
  Stable initially, then declines. Ends below starting value.

* DSSL.NS
  Highly volatile with significant drops. Overall loss.

---

## Insights

* FMCG stocks (Nestle, Hindunilvr) show relatively stable behavior
* Banking stock (HDFC) experienced downward pressure
* Smaller-cap stock (DSSL) showed high volatility
* Some stocks gained mid-year but could not sustain momentum

---

## Key Takeaways

* Timing plays an important role, not just stock selection
* Volatility can significantly impact returns
* Consistency is more valuable than short-term spikes

---

## Possible Improvements

* Add more stocks or sectors
* Compare with NIFTY 50 index
* Include risk metrics such as volatility or Sharpe ratio
* Add technical indicators (moving averages, RSI)
* Export results to CSV or dashboard

---

## How to Run

```bash
pip install yfinance pandas numpy matplotlib
python your_script_name.py
```

---

## Conclusion

This project provides a simple way to compare stock performance using normalized returns.
It helps in understanding trends, volatility, and relative performance over time.

---
