"""Gets prices and turns them into daily returns."""

import yfinance as yf
import os
import pandas as pd

def to_returns(close):
    return(close/close.shift(1) - 1).dropna()   #.dropna() removes the first row which is NaN after calculating returns

#Caching the prices data to a CSV file
def load_prices(tickers, start, end, path="data/prices.csv"):
    """Load close prices from cache, or download and save them."""
    if os.path.exists(path):
        close = pd.read_csv(path, index_col=0, parse_dates=True)
    else:
        prices = yf.download(tickers, start=start, end=end)
        close = prices["Close"]
        os.makedirs("data", exist_ok=True)    #makes the data folder if it isn't there
        close.to_csv(path)
    return close

if __name__ == "__main__":  #runs only if this file is executed directly. Skipped when imported elsewhere
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")

    returns = to_returns(close)
    print(returns.head())   #prints clean returns data
