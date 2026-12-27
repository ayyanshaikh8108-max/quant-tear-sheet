#Tear sheet as a web page

import streamlit as st
from src.data import load_prices, to_returns
from src.metrics import summary_table
from src.plots import plot_growth, plot_drawdown, plot_rolling_sharpe

# ---------- Load data ----------
close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
returns = to_returns(close)

# ---------- Page title ----------
st.title("Quant Tear Sheet: DIS vs SPY")    #big heading

# ---------- Date picker ----------
first = returns.index[0]
last = returns.index[-1]

start = st.date_input("Start date", first, min_value=first, max_value=last)
end = st.date_input("End date", last, min_value=start, max_value=last)

returns = returns.loc[str(start):str(end)]

# ---------- Metrics table ----------
st.dataframe(summary_table(returns))                    #metrics table

# ---------- Charts ----------
st.pyplot(plot_growth(returns), clear_figure=True)          #chart 1
st.pyplot(plot_drawdown(returns), clear_figure=True)            #chart 2
st.pyplot(plot_rolling_sharpe(returns), clear_figure=True)      #chart 3
