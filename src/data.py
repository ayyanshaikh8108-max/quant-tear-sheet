import yfinance as yf

def to_returns(close):
    return(close/close.shift(1) - 1).dropna()

prices= yf.download(["SPY", "DIS"], start="2015-01-01", end="2026-12-19")
print(prices.head())    #prints first 5 rows of the dataframe
print(type(prices))

close = prices["Close"]

returns = (close/close.shift(1) - 1).dropna()   #dropna() removes the first row which is NaN after calculating returns
print(returns.head())

