"""Draws the tear sheet charts: growth of £1, drawdown and rolling Sharpe."""
import matplotlib.pyplot as plt
from src.data import load_prices, to_returns

# ---------- Growth of £1 ----------
def plot_growth(returns):
    """Growth of £1 invested at the start."""
    wealth = (1 + returns).cumprod()    #what £1 has grown to by each day
    fig, ax = plt.subplots(num="Growth of £1", figsize=(12, 4))           #makes a blank page with an empty chart on it
    for ticker in wealth.columns:     #same loop idea as summary_table
        ax.plot(wealth[ticker], label=ticker)       #draws that ticker's line and name it
    ax.set_title("Growth of £1: DIS vs SPY")
    ax.set_ylabel("Value of £1 invested (£)")
    ax.set_xlabel("Date")                           
    ax.legend()
    return fig      #hands the finished chart back so it can be reused

# ---------- Drawdown ----------
def plot_drawdown(returns):
    """How far below its best point each ticker is."""
    wealth = (1 + returns).cumprod()
    peak = wealth.cummax()
    drawdown = (wealth / peak) - 1
    fig, ax = plt.subplots(num="Drawdown")
    for ticker in drawdown.columns:
        ax.plot(drawdown[ticker] * 100, label=ticker)  #multiply by 100 to get percentages
    ax.set_title("Drawdown: DIS vs SPY")
    ax.set_ylabel("Drawdown (%)")
    ax.set_xlabel("Date")
    ax.legend()
    return fig

# ---------- Rolling Sharpe ----------
def plot_rolling_sharpe(returns, window=252, risk_free=0.0):
    """Sharpe ratio over the past year, worked out each day."""
    average = returns.rolling(window).mean() * 252      #average yearly return over the past year
    volatility = returns.rolling(window).std() * (252 ** 0.5)      #annual volatility over the past year
    sharpe = (average - risk_free) / volatility
    fig, ax = plt.subplots(num="Rolling Sharpe")
    for ticker in sharpe.columns:
        ax.plot(sharpe[ticker], label=ticker)
    ax.set_title(f"Rolling Sharpe Ratio ({window} days)")
    ax.axhline(0, color="grey", linewidth=1)    #flat line at 0 for reference
    ax.set_ylabel("Sharpe ratio")
    ax.set_xlabel("Date")
    ax.legend()
    return fig

# ---------- Test area ----------
if __name__ == "__main__":
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")     #gets the prices
    returns = to_returns(close)     #turns prices into daily returns
    plot_growth(returns)    #builds the chart
    plot_drawdown(returns)  #builds the drawdown chart
    plot_rolling_sharpe(returns)   #builds the rolling sharpe chart
    plt.show()   #opens the chart in a window