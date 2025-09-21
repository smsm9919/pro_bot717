# pro-bingx-futures-protected-v2
- Futures 15m, 60% alloc, 10x, **Live** افتراضيًا.
- **NO entry unless TP/SL embedded in the entry order** (safe on gateways that disallow pre-position reduceOnly).
- Compatible with your `bot_core.py` as-is (نفس التواقيع). لو الملف غير موجود يستخدم ccxt.
- Protections: retries, backoff, circuit breaker, keep-alive, /health.
- UI: /setup للمفاتيح و /metrics للوحة المؤشرات.

Render:
- Build: `pip install -r requirements.txt`
- Start: `gunicorn fix_bind_port:app --bind 0.0.0.0:$PORT`
- Env: `BINGX_API_KEY`, `BINGX_API_SECRET`, `TRADE_MODE` (live), `BINGX_GA` (اختياري).
