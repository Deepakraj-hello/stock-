from __future__ import annotations


def get_dashboard_html() -> str:
    return """<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>Indian Stock Assistant</title>
  <style>
    :root { color-scheme: dark; }
    body { font-family: Arial, sans-serif; margin: 0; background: #0b1220; color: #e5e7eb; }
    .container { max-width: 760px; margin: 0 auto; padding: 24px; }
    .card { background: #111827; border: 1px solid #1f2937; border-radius: 12px; padding: 16px; margin-top: 16px; }
    input, select, button { border-radius: 8px; border: 1px solid #374151; background: #0f172a; color: #e5e7eb; padding: 10px; }
    button { cursor: pointer; background: #2563eb; border: none; }
    .grid { display: grid; grid-template-columns: 2fr 1fr 1fr auto; gap: 10px; }
    .label { color: #9ca3af; font-size: 12px; }
    .value { font-size: 18px; font-weight: 700; margin-top: 4px; }
    .status-buy { color: #34d399; }
    .status-sell { color: #f87171; }
    .status-hold { color: #fbbf24; }
    .muted { color: #9ca3af; }
  </style>
</head>
<body>
  <div class=\"container\">
    <h1>Indian Stock Assistant</h1>
    <p class=\"muted\">Free MVP interface for technical recommendation checks (not financial advice).</p>

    <div class=\"card\">
      <div class=\"grid\">
        <input id=\"symbol\" placeholder=\"RELIANCE\" value=\"RELIANCE\" />
        <select id=\"period\">
          <option value=\"1mo\">1mo</option>
          <option value=\"3mo\">3mo</option>
          <option value=\"6mo\" selected>6mo</option>
          <option value=\"1y\">1y</option>
        </select>
        <select id=\"interval\">
          <option value=\"1d\" selected>1d</option>
          <option value=\"1h\">1h</option>
          <option value=\"15m\">15m</option>
        </select>
        <button id=\"analyzeBtn\">Analyze</button>
      </div>
    </div>

    <div class=\"card\" id=\"result\" style=\"display:none\">
      <div class=\"label\">Signal</div>
      <div id=\"signal\" class=\"value\"></div>
      <div style=\"display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px\">
        <div><div class=\"label\">Close</div><div id=\"close\" class=\"value\"></div></div>
        <div><div class=\"label\">EMA20</div><div id=\"emaFast\" class=\"value\"></div></div>
        <div><div class=\"label\">EMA50</div><div id=\"emaSlow\" class=\"value\"></div></div>
        <div><div class=\"label\">RSI14</div><div id=\"rsi\" class=\"value\"></div></div>
      </div>
      <p id=\"trend\" class=\"muted\" style=\"margin-top:12px\"></p>
      <p id=\"error\" class=\"status-sell\"></p>
    </div>
  </div>

<script>
async function analyze() {
  const symbol = document.getElementById('symbol').value.trim();
  const period = document.getElementById('period').value;
  const interval = document.getElementById('interval').value;
  const resEl = document.getElementById('result');
  const errEl = document.getElementById('error');
  errEl.textContent = '';
  resEl.style.display = 'block';

  try {
    const response = await fetch(`/analyze/${encodeURIComponent(symbol)}?period=${period}&interval=${interval}`);
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || 'Failed to analyze symbol');

    const signalEl = document.getElementById('signal');
    signalEl.textContent = data.signal.toUpperCase();
    signalEl.className = 'value ' + (
      data.signal === 'watch_buy' ? 'status-buy' : data.signal === 'watch_sell' ? 'status-sell' : 'status-hold'
    );

    document.getElementById('close').textContent = data.close;
    document.getElementById('emaFast').textContent = data.ema_fast;
    document.getElementById('emaSlow').textContent = data.ema_slow;
    document.getElementById('rsi').textContent = data.rsi;
    document.getElementById('trend').textContent = `Trend: ${data.trend}`;
  } catch (error) {
    errEl.textContent = error.message;
  }
}

document.getElementById('analyzeBtn').addEventListener('click', analyze);
</script>
</body>
</html>
"""
