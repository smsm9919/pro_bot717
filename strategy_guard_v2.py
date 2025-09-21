from typing import Tuple
def _entry_side(side: str) -> str:
    return 'buy' if side=='long' else 'sell'
def enter_with_embedded_protection(exchange_or_core, symbol: str, side: str, qty: float, entry_price: float, atr: float) -> Tuple[bool, str]:
    if qty <= 0:
        return False, "qty<=0"
    tp = entry_price + 1.2*atr if side=='long' else entry_price - 1.2*atr
    sl = entry_price - 1.2*atr if side=='long' else entry_price + 1.2*atr
    CANDIDATES = [
        dict(type='market', side=_entry_side(side), params={'reduceOnly': False, 'takeProfitPrice': tp, 'stopLossPrice': sl}),
        dict(type='MARKET', side=_entry_side(side), params={'reduceOnly': False, 'takeProfitPrice': tp, 'stopLossPrice': sl}),
        dict(type='market', side=_entry_side(side), params={'reduceOnly': False, 'tpPrice': tp, 'slPrice': sl}),
        dict(type='market', side=_entry_side(side), params={'reduceOnly': False, 'tp': tp, 'sl': sl}),
    ]
    last_err = ""
    for spec in CANDIDATES:
        try:
            exchange_or_core.create_order(symbol, spec['type'], spec['side'], qty, params=spec['params'])
            return True, f"{side} with embedded TP={tp:.6f} / SL={sl:.6f}"
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            continue
    return False, f"exchange rejected embedded TP/SL ({last_err})"
