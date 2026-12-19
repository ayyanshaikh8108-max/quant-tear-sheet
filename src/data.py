import yfinance as yf

prices= yf.download(["SPY", "DIS"], start="2015-01-01", end="2026-12-19")
print(prices.head())
print(type(prices))

close = prices["Close"]

returns = (close/close.shift(1) - 1).dropna()
print(returns.head())