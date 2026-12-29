# Quant Tear Sheet: DIS vs SPY

A dashboard that compares Disney (DIS) with the US stock market (SPY) from January 2015 to December 2026.

![Dashboard](Charts/dashboard.png)

## Why I built this
I built this tear sheet to compare Disney's stock with the market. I was interested in how Marvel Studios might have affected its parent company's value. However, this only shows how Disney did overall, so it can't separate Marvel's effect, but it's a starting point.

## What I found
- $1 in Disney grew to about $1.50, while $1 in SPY grew to about $4.30.
- Disney's Sharpe ratio was 0.27, against 0.78 for SPY.
- Disney's biggest fall was about 61%, against 34% for SPY.

## What it shows
- **Metrics:** annual return, volatility, Sharpe, Sortino, max drawdown, beta, alpha, correlation and R-squared
- **Charts:** growth of $1, drawdown and rolling Sharpe
- **Date picker:** choose any period and everything updates

Sharpe, Sortino and alpha assume a risk-free rate of 0%.

## How to run it
Download the project, open a terminal in its folder, then run:
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Tests
Five metrics are checked against made-up returns with known answers:
```bash
python -m pytest
```
