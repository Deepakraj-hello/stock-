from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from app.analysis import as_dict, build_signal
from app.data import fetch_history
from app.ui import get_dashboard_html

app = FastAPI(title="Indian Stock Assistant API", version="0.1.0")

@app.get("/", response_class=HTMLResponse)
def dashboard() -> str:
    return get_dashboard_html()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/analyze/{symbol}")
def analyze_symbol(symbol: str, period: str = "6mo", interval: str = "1d") -> dict:
    try:
        history = fetch_history(symbol=symbol, period=period, interval=interval)
        result = build_signal(symbol, history)
        return as_dict(result)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Unexpected error: {exc}") from exc
