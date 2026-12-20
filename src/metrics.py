from src.data import load_prices, to_returns

def annualised_return(returns):
    """Average yearly return compunded"""
    total_growth = (1 + returns).prod()     # turn daily returns into growth factors (1.01 = +1%) and multiply them all = total growth over the period
    T = len(returns)                        # number of trading days in the data
    return total_growth ** (252/T) - 1          # convert total growth to a per-year rate (252 trading days a year), then -1 to turn the growth factor back into a return

if __name__ == "__main__":
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
    returns = to_returns(close)
    print(returns.head())
    print(annualised_return(returns))        # annualised return for each ticker

