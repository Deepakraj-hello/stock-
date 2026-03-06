from __future__ import annotations

import pandas as pd
import yfinance as yf


SUFFIX = ".NS"


def normalize_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if "." in symbol:
        return symbol
    return f"{symbol}{SUFFIX}"


def fetch_history(symbol: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    ticker = yf.Ticker(normalize_symbol(symbol))
    data = ticker.history(period=period, interval=interval, auto_adjust=False)
    if data.empty:
        raise ValueError(f"No data returned for symbol={symbol}")
    return data
