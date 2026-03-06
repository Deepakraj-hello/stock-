# stock-
Personal AI trading assistant for the Indian stock market (recommendations only).

## Stage 2 (current)
This repository now includes a working **MVP backend API + basic interface**:
- Fetches free market data using `yfinance` (NSE symbols by default).
- Computes baseline technical metrics (EMA20, EMA50, RSI14).
- Returns a recommendation state: `watch_buy`, `watch_sell`, or `hold`.
- Includes a built-in web page to enter symbol/period/interval and view results.

## Project Structure
- `app/main.py` → FastAPI endpoints + dashboard route (`/`).
- `app/ui.py` → simple HTML/JS interface.
- `app/data.py` → symbol normalization and historical data fetch.
- `app/analysis.py` → technical signal logic.
- `tests/test_analysis.py` + `tests/test_ui.py` → unit tests.

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open dashboard at: `http://127.0.0.1:8000/`
Open API docs at: `http://127.0.0.1:8000/docs`

## API Endpoints
- `GET /health`
- `GET /analyze/{symbol}?period=6mo&interval=1d`

Example:
```bash
curl "http://127.0.0.1:8000/analyze/RELIANCE"
```

## Next Stage Plan
1. Add fundamental-analysis module (valuation, growth, leverage quality checks).
2. Add watchlist storage (SQLite) and daily summary jobs.
3. Add Telegram/email alerts.
4. Add explanation layer in chatbot-friendly language.
5. Add paper-trading simulation before any automation.
