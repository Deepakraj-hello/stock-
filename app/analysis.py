from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd


@dataclass
class SignalResult:
    symbol: str
    close: float
    ema_fast: float
    ema_slow: float
    rsi: float
    trend: str
    signal: str


def _compute_rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, min_periods=period, adjust=False).mean()
    rs = avg_gain / avg_loss.replace(0, pd.NA)
    rsi = 100 - (100 / (1 + rs))
    return rsi.fillna(50)


def build_signal(symbol: str, history: pd.DataFrame) -> SignalResult:
    if history.empty or "Close" not in history:
        raise ValueError("History must include non-empty Close data")

    data = history.copy()
    data["ema_fast"] = data["Close"].ewm(span=20, adjust=False).mean()
    data["ema_slow"] = data["Close"].ewm(span=50, adjust=False).mean()
    data["rsi"] = _compute_rsi(data["Close"])  # 14-period RSI

    last = data.iloc[-1]
    trend = "bullish" if last["ema_fast"] > last["ema_slow"] else "bearish"

    if trend == "bullish" and last["rsi"] < 70:
        signal = "watch_buy"
    elif trend == "bearish" and last["rsi"] > 30:
        signal = "watch_sell"
    else:
        signal = "hold"

    return SignalResult(
        symbol=symbol.upper(),
        close=round(float(last["Close"]), 2),
        ema_fast=round(float(last["ema_fast"]), 2),
        ema_slow=round(float(last["ema_slow"]), 2),
        rsi=round(float(last["rsi"]), 2),
        trend=trend,
        signal=signal,
    )


def as_dict(result: SignalResult) -> dict[str, Any]:
    return {
        "symbol": result.symbol,
        "close": result.close,
        "ema_fast": result.ema_fast,
        "ema_slow": result.ema_slow,
        "rsi": result.rsi,
        "trend": result.trend,
        "signal": result.signal,
    }
