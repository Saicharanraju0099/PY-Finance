# Reliance Stock Candlestick Visualization

This project fetches historical stock data for Reliance Industries from the National Stock Exchange (NSE) and visualizes it using an interactive candlestick chart built with Plotly.

## Overview

* Retrieves historical stock price data using `yfinance`
* Cleans and processes the dataset
* Displays an interactive candlestick chart
* Supports zooming, panning, and hover-based OHLC inspection

## Technologies Used

* Python
* yfinance
* Plotly
* datetime

## Installation

Install the required dependencies before running the script:

```bash
pip install yfinance plotly
```

## Project Structure

```
project/
│── main.py
│── README.md
```

## How It Works

1. Defines a date range starting from January 1, 2023, to the current date
2. Downloads stock data for `RELIANCE.NS` using Yahoo Finance
3. Cleans the dataset by:

   * Removing NaN values
   * Converting values to float
4. Resets the index to use Date as a column
5. Plots a candlestick chart using Plotly

## Usage

Run the script:

```bash
python main.py
```

The chart will open in your default browser or interactive environment.

## Features

* Interactive candlestick chart
* Dark theme visualization
* Hover to view Open, High, Low, Close (OHLC) values
* Zoom and pan functionality
* Clean UI without range slider

## Code Explanation

### Data Fetching

```python
data = yf.download("RELIANCE.NS", start=start, end=end)
```

Fetches stock data from Yahoo Finance.

### Data Cleaning

```python
data = data.dropna()
data = data.astype(float)
```

Ensures data consistency and removes missing values.

### Visualization

```python
fig = go.Figure(data=[go.Candlestick(...)])
```

Creates an interactive candlestick chart using Plotly.

## Notes

* Use `.NS` for NSE stocks and `.BO` for BSE stocks
* Ensure internet connection for data fetching
* Works best in environments that support interactive plots

## Future Improvements

* Add technical indicators (Moving Average, RSI, MACD)
* Support multiple stock comparisons
* Export charts as images or HTML
* Add real-time data streaming

## License

This project is open-source and free to use for educational purposes.
