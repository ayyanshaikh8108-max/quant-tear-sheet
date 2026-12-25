"""Calculates performance metrics from daily returns."""
import pandas as pd
from src.data import load_prices, to_returns

# ---------- Annual return ----------
def annual_return(returns):
    """Average yearly return compounded"""
    total_growth = (1 + returns).prod()     # turn daily returns into growth factors (1.01 = +1%) and multiply them all = total growth over the period
    T = len(returns)                        # number of trading days in the data
    return total_growth ** (252/T) - 1          # convert total growth to a per-year rate (252 trading days a year), then -1 to turn the growth factor back into a return

# ---------- Annual volatility ----------
def annual_volatility(returns):
    """Annual volatility: how bumpy the returns are per year"""
    daily_volatility = returns.std()        #data is daily returns, so the standard deviation is daily volatility
    return daily_volatility * (252 ** 0.5)      #returns annual volatility by multiplying daily volatility by the square root of 252)

# ---------- Sharpe ratio ----------
def sharpe_ratio(returns, risk_free=0.0):
    """Return per unit of risk, given r_f=0.0"""
    return (returns.mean() * 252 - risk_free) / annual_volatility(returns)

# ---------- Max drawdown ----------
def max_drawdown(returns):
    """Largest peak-to-trough decline."""
#Drawdown formula = (trough / peak) - 1. We don't know the trough yet, so test every day's balance as a possible trough; .min() then picks the worst.
    wealth = (1 + returns).cumprod()    #balance each day, starting from £1
    peak = wealth.cummax()               #best balance so far
    drawdown = (wealth / peak) - 1       #how far below the best, each day
    return drawdown.min()               #the worst day

# ---------- Beta ----------
def beta(asset_returns, benchmark_returns):     #asset is the stock we are analyzing, benchmark is the market index we are comparing it to
    """How much the asset moves relative to the benchmark."""
    T = len(asset_returns)
    asset_dev = asset_returns - asset_returns.mean()
    benchmark_dev = benchmark_returns - benchmark_returns.mean()
    covariance = (asset_dev * benchmark_dev).sum() / (T - 1)
    variance = (benchmark_dev ** 2).sum() / (T - 1)
    return covariance / variance

# ---------- Alpha ----------
def alpha(asset_returns, benchmark_returns, risk_free=0.0):
    """Excess return over the benchmark."""
    b = beta(asset_returns, benchmark_returns)
    rf_daily = risk_free / 252
    daily_alpha = asset_returns.mean() - rf_daily - (b * (benchmark_returns.mean() - rf_daily))
    annual_alpha = daily_alpha * 252
    return annual_alpha

# ---------- Correlation ----------
def correlation(asset_returns, benchmark_returns):
    """How closely the asset moves with the benchmark."""
    T = len(asset_returns)
    asset_dev = asset_returns - asset_returns.mean()
    benchmark_dev = benchmark_returns - benchmark_returns.mean()
    covariance = (asset_dev * benchmark_dev).sum() / (T - 1)
    rho = covariance / (asset_returns.std() * benchmark_returns.std())
    return rho

# ---------- R squared ----------
def r_squared(asset_returns, benchmark_returns):
    """How much of the asset's movement is explained by the benchmark."""
    coefficient_of_determination = correlation(asset_returns, benchmark_returns) ** 2
    return coefficient_of_determination

# ---------- Sortino ratio ----------
def sortino_ratio(returns, risk_free=0.0):
    """Like Sharpe, but only counts the bad volatility (downside risk)."""
    target_return = risk_free / 252     #converts annual target to daily 
                                        #target return is the minimum acceptable return, which is the risk-free rate in this case
    downside = (returns - target_return).clip(upper=0)
    squared = downside ** 2
    average = squared.mean()
    daily_downside_deviation = average ** 0.5       #dowside deviation is the square root of the average squared downside returns
    downside_deviation = daily_downside_deviation * (252 ** 0.5)     #annualizes the downside deviation
    sortino_ratio = (returns.mean() * 252 - risk_free) / downside_deviation   #use risk_free here instead of target_return. Were comparing annual return to the rf rate, not the daily target return.
    return sortino_ratio

# ---------- Summary table ----------
def summary_table(returns, benchmark="SPY"):
    betas = {}
    alphas = {}
    rhos = {}                         
    r_squareds = {}     #create empty dictionaries to store beta and alpha values for each ticker
    for ticker in returns.columns:      #need a for loop to switch between calculating [DIS vs SPY] and [SPY vs SPY]. The returns dataframe has columns for each ticker, so we can loop through them.
        betas[ticker] = beta(returns[ticker], returns[benchmark])
        alphas[ticker] = alpha(returns[ticker], returns[benchmark])     
        rhos[ticker] = correlation(returns[ticker], returns[benchmark])
        r_squareds[ticker] = r_squared(returns[ticker], returns[benchmark])     #note: the tickers are DIS and SPY, and the benchmark is SPY only.

    table = pd.DataFrame({
    "Annual return": annual_return(returns),
    "Annual volatility": annual_volatility(returns),
    "Sharpe ratio": sharpe_ratio(returns),
    "Max drawdown": max_drawdown(returns),
    "Beta": pd.Series(betas),
    "Alpha": pd.Series(alphas),
    "Correlation": pd.Series(rhos),
    "R-squared": pd.Series(r_squareds),      #turns the empty dictionaries into pandas columns with labels.
    "Sortino ratio": sortino_ratio(returns)
    })
    return table.T.round(3)     #transpose and round to 3 decimal places

# ---------- Test area ----------
if __name__ == "__main__":
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
    returns = to_returns(close)

    print(summary_table(returns))
