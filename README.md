# Breakout Momentum Trading System
This project implements a systematic breakout-momentum trading strategy using historical stock market data.

The strategy identifies breakout opportunities by detecting price movements above rolling resistance levels and confirms trade entries using momentum and volume-based indicators.

The system includes:
- Breakout detection using rolling highs
- RSI momentum confirmation
- Volume confirmation
- Position management
- Entry and exit rules
- Backtesting framework
- Strategy performance visualization
- Sharpe Ratio evaluation


## Features

- Historical market data collection using Yahoo Finance
- Breakout detection using rolling 20-day highs
- Momentum confirmation using RSI
- Volume-based trade confirmation
- Rule-based trade entry and exit
- Position tracking system
- Backtesting engine
- Cumulative return analysis
- Sharpe Ratio calculation

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- yfinance
- ta

## Performance Metrics

- Number of Buy Signals: 3
- Sharpe Ratio: 1.06
- Strategy vs Buy-and-Hold comparison implemented

