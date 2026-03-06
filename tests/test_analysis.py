import pandas as pd

from app.analysis import build_signal


def test_build_signal_bullish_watch_buy() -> None:
    closes = [100 + i for i in range(80)]
    df = pd.DataFrame({"Close": closes})
    result = build_signal("RELIANCE", df)

    assert result.symbol == "RELIANCE"
    assert result.trend == "bullish"
    assert result.signal in {"watch_buy", "hold"}
    assert 0 <= result.rsi <= 100


def test_build_signal_rejects_empty_data() -> None:
    df = pd.DataFrame(columns=["Close"])
    try:
        build_signal("TCS", df)
    except ValueError as exc:
        assert "non-empty Close" in str(exc)
    else:
        raise AssertionError("Expected ValueError for empty history")
