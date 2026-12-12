"""Risk metrics for a backtest, worked out from the minute by minute account value."""

from math import sqrt
from statistics import mean, stdev

TRADING_DAYS = 252
MINUTES_PER_DAY = 390


def max_drawdown(values):
    """
    The largest fall from a peak to a later low.

    :param values: list | account values in time order
    :return: float | a fraction, so 0.25 means the account fell 25%
    """
    peak = None
    worst = 0.0
    for value in values:
        if peak is None or value > peak:
            peak = value
        if peak > 0:
            worst = max(worst, (peak - value) / peak)
    return worst


def daily_returns(values, start, minutes_per_day=MINUTES_PER_DAY):
    """
    The fractional change in account value over each day, using end of day values.

    :param start: float | account value before the first day
    """
    closes = [start] + values[minutes_per_day - 1::minutes_per_day]
    return [(b - a) / a for a, b in zip(closes, closes[1:]) if a]


def volatility(returns):
    """Annualised volatility, or None when there are fewer than two days."""
    if len(returns) < 2:
        return None
    return stdev(returns) * sqrt(TRADING_DAYS)


def sharpe_ratio(returns):
    """Annualised Sharpe ratio with a zero risk free rate, or None when undefined."""
    if len(returns) < 2:
        return None
    spread = stdev(returns)
    if spread < 1e-12:
        return None
    return mean(returns) / spread * sqrt(TRADING_DAYS)


def risk_metrics(values, start):
    returns = daily_returns(values, start)
    sharpe, vol = sharpe_ratio(returns), volatility(returns)
    return {
        "max_drawdown": round(max_drawdown([start] + values), 4),
        "volatility": None if vol is None else round(vol, 4),
        "sharpe_ratio": None if sharpe is None else round(sharpe, 2),
    }
