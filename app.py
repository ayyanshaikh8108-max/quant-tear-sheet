"""Tear sheet as a web page"""
import streamlit as st
import matplotlib.pyplot as plt
from src.data import load_prices, to_returns
from src.metrics import summary_table
from src.plots import plot_growth, plot_drawdown, plot_rolling_sharpe

st.set_page_config(layout="wide")      #uses the full width
plt.style.use("dark_background")       #uses dark background suitable text
plt.rcParams["figure.facecolor"] = "#171614"    #colour around the chart
plt.rcParams["axes.facecolor"] = "#171614"      #colour inside the chart

# ---------- Load data ----------
close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
returns = to_returns(close)

# ---------- Page title ----------
st.title("Quant Tear Sheet: DIS vs SPY")    #big heading

# ---------- Date picker ----------
first = returns.index[0]
last = returns.index[-1]

left, right = st.columns(2)            #two dates side by side
start = left.date_input("Start date", first, min_value=first, max_value=last)
end = right.date_input("End date", last, min_value=start, max_value=last)

returns = returns.loc[str(start):str(end)]

# ---------- Metric cards ----------
table = summary_table(returns)
dis = table["DIS"]                     #Disney's column

a, b, c, d = st.columns(4)             #first row
a.metric("Annual return", f"{dis['Annual return']:.1%}", border=True)
b.metric("Annual volatility", f"{dis['Annual volatility']:.1%}", border=True)
c.metric("Sharpe ratio", f"{dis['Sharpe ratio']:.2f}", border=True)
d.metric("Max drawdown", f"{dis['Max drawdown']:.1%}", border=True)

a, b, c, d = st.columns(4)             #second row
a.metric("Beta", f"{dis['Beta']:.2f}", border=True)
b.metric("Alpha", f"{dis['Alpha']:.1%}", border=True)
c.metric("R-squared", f"{dis['R-squared']:.2f}", border=True)
d.metric("Sortino ratio", f"{dis['Sortino ratio']:.2f}", border=True)

# ---------- Metrics table ----------
with st.expander("All metrics: DIS vs SPY"):
    st.dataframe(table)

# ---------- Charts ----------
st.pyplot(plot_growth(returns), clear_figure=True)               #growth of £1

left, right = st.columns(2)                                      #split the page in two
left.pyplot(plot_drawdown(returns), clear_figure=True)           #drawdown
right.pyplot(plot_rolling_sharpe(returns), clear_figure=True)    #rolling sharpe
