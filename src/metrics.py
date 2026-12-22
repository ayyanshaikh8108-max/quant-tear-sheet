"""Calculates performance metrics from daily returns."""

from src.data import load_prices, to_returns

# ---------- Annual return ----------
def annual_return(returns):
    """Average yearly return compunded"""
    total_growth = (1 + returns).prod()     # turn daily returns into growth factors (1.01 = +1%) and multiply them all = total growth over the period
    T = len(returns)                        # number of trading days in the data
    return total_growth ** (252/T) - 1          # convert total growth to a per-year rate (252 trading days a year), then -1 to turn the growth factor back into a return

# ---------- Annual volatility ----------
def annual_volatility(returns):
    """Annual volatility: how bumpy the returns are per year"""
    daily_volatility = returns.std()        #data is daily returns, so the standard deviation is daily volatility
    return daily_volatility * (252 ** 0.5)  #returns annual volatility by multiplying daily volatility by the square root of 252)

# ---------- Sharpe ratio ----------
def sharpe_ratio(returns, risk_free=0.0):
    """Return per unit of risk, given rf=0.0"""
    return (annual_return(returns) - risk_free) / annual_volatility(returns)

# ---------- Test area ----------
if __name__ == "__main__":
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
    returns = to_returns(close)
    print(returns.head())
    print(annual_return(returns))        # annual return for each ticker
    print(annual_volatility(returns))    # annual volatility for each ticker
    print(sharpe_ratio(returns))          # sharpe ratio for each ticker
    