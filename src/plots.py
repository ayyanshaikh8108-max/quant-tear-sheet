import matplotlib.pyplot as plt
from src.data import load_prices, to_returns

# ---------- Growth of £1 ----------
def plot_growth(returns):
    """Growth of £1 invested at the start."""
    wealth = (1 + returns).cumprod()    #what £1 has grown to by each day
    fig, ax = plt.subplots(num="Growth of £1")           #makes a blank page (fig) with an empty 
    for ticker in wealth.columns:     #same loop idea as summary_table
        ax.plot(wealth[ticker], label=ticker)       #draws that ticker's line and name it
    ax.set_title("Growth of £1: DIS vs SPY")
    ax.set_ylabel("Value of £1 invested (£)")
    ax.set_xlabel("Date")                           
    ax.legend()
    return fig      #hands the finished chart back so it can be reused

# ---------- Test area ----------
if __name__ == "__main__":
    close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")     #gets the prices
    returns = to_returns(close)     #turns prices into daily returns
    plot_growth(returns)    #builds the chart
    plt.show()   #opens the chart in a window