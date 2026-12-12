# React-Python-Backtester
A full-stack web application used to test how well my algorithmic stock trading bot is doing. React frontend, Flask backend, PostgreSQL database.


# Demo (in progress)


https://github.com/user-attachments/assets/a2a1bc53-2f56-48b7-95e1-02930b176589

# Risk metrics
Each backtest also reports:
- **Max drawdown:** the largest fall from a peak in account value
- **Volatility:** how much daily returns vary, scaled to a year
- **Sharpe ratio:** return per unit of risk, scaled to a year, with a zero risk-free rate

The code is in `backtester/risk.py`. Run its tests from `backtester` with `python test_risk.py`.

# Credits
Based on [LSTM-Stock-Trading-Bot](https://github.com/allenye66/LSTM-Stock-Trading-Bot) by Allen Ye. The risk metrics were added in this version.
