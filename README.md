# stock-
Personal AI trading assistant for the Indian stock market (recommendations only).

## Goal
Build a **free, open-source, low-error** assistant that guides Indian market decisions across
**technical + fundamental analysis**, provides **entry/exit guidance**, and delivers **daily
updates + real-time alerts**. It is **recommendation-only now** with a path to optional
automation in the future (order placement later).

## Scope (as requested)
- **Market**: India (NSE/BSE) now; expandable to other markets later.
- **Horizon**: Intraday, swing, and long-term.
- **Budget**: Zero (free/open-source data + tools).
- **Interface**: English **chatbot** (with charts/visuals if possible).
- **Risk**: Use expert-style risk management (position sizing, stop-loss, max loss).
- **Output**: Daily summaries + real-time alerts.
- **Signals**: End-to-end coverage (technical + fundamental).

## Constraints & Non-Goals (for MVP)
- **No paid APIs** (only free tiers or open data).
- **No auto-trading** in MVP.
- **No financial guarantees**; must display risk disclaimer.
- **Minimize errors** by relying on stable, well-maintained sources.

## Proposed MVP Architecture (free-first)
1. **Data ingestion**
   - **EOD / delayed**: Yahoo Finance (via `yfinance`), NSE open data.
   - **Intraday** (free): Limited/free sources (e.g., Yahoo Finance 1m/5m where available).
2. **Analysis engine**
   - Technical: RSI, MACD, EMAs, VWAP, ATR, support/resistance, trend.
   - Fundamental: P/E, P/B, ROE, debt/equity, earnings growth, sector peers.
3. **Decision layer**
   - Rule-based signals + risk filters + confidence score.
4. **Alerting**
   - Local notifications / email / Telegram (free) for watchlist triggers.
5. **Chatbot interface**
   - Local web app (Streamlit/FastAPI) with a simple chat UI + charts.
6. **Storage**
   - SQLite for watchlists, signals, and daily snapshots.

## Risk Management (baseline)
- **Position sizing** (e.g., risk 1% of capital per trade).
- **Stop-loss** via ATR or structure (swing low/high).
- **Take-profit** target using R:R (e.g., 1:2).
- **Max daily loss** to stop trading.
- **Trade journal** for accountability.

## Future Phase (optional)
- Broker integration (Zerodha/Upstox/Angel) for auto orders.
- Real-time paid data (optional).
- Portfolio optimization and rebalancing.

## Immediate Next Steps
1. Confirm **priority features** for MVP (watchlist, alerts, summaries).
2. Choose **data sources** (free-only) and acceptable delay.
3. Decide **deployment** (local laptop vs. free cloud).
4. Define **risk parameters** (capital, max risk, R:R).
5. Approve **technical indicators + fundamental ratios** list.
6. Start with **NSE 50 watchlist** (or your custom list).
