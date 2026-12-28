"""Checks the metrics against small made-up returns with known answers."""

import pandas as pd
import pytest
from src.metrics import annual_return, max_drawdown, beta, sharpe_ratio, sortino_ratio

# ---------- Max drawdown ----------
def test_max_drawdown():
    returns = pd.Series([0.10, -0.50, 0.20])      #up 10%, down 50%, up 20%
    assert max_drawdown(returns) == pytest.approx(-0.50)

# ---------- Annual return ----------
def test_annual_return():
    returns = pd.Series([0.10] + [0.0] * 251)      #up 10% on day one, then flat for 251 days
    assert annual_return(returns) == pytest.approx(0.10)

# ---------- Beta ----------
def test_beta():
    spy = pd.Series([0.01, -0.02, 0.03])      #made-up market returns
    stock = spy * 2                           #moves exactly twice as much every day
    assert beta(stock, spy) == pytest.approx(2) #moves approx. 2 as SPY moves 1%

# ---------- Sharpe ratio ----------
def test_sharpe_ratio():
    returns = pd.Series([0.01, 0.02, 0.03])      #average 2%, volatility 1%
    assert sharpe_ratio(returns) == pytest.approx(2 * 252 ** 0.5)

# ---------- Sortino ratio ----------
def test_sortino_ratio():
    returns = pd.Series([0.02, 0.02, 0.02, -0.02])      #average 1%, downside volatility 1%
    assert sortino_ratio(returns) == pytest.approx(1 * 252 ** 0.5)
