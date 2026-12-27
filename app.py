#Tear sheet as a web page
import streamlit as st
from src.data import load_prices, to_returns
from src.metrics import summary_table
from src.plots import plot_growth, plot_drawdown, plot_rolling_sharpe

close = load_prices(["SPY", "DIS"], "2015-01-01", "2026-12-19")
returns = to_returns(close)

st.title("Quant Tear Sheet: DIS vs SPY")                    #big heading
st.dataframe(summary_table(returns))                        #metrics table
st.pyplot(plot_growth(returns), clear_figure=True)          #chart 1
st.pyplot(plot_drawdown(returns), clear_figure=True)        #chart 2
st.pyplot(plot_rolling_sharpe(returns), clear_figure=True)  #chart 3
