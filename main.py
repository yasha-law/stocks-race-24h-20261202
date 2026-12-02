import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars


SYMBOLS = ("QQQX", "SPYX", "TSLAX")
TARGET_BPS = 3000
BAND_BPS = 30  # 0.30 percentage points
MIN_TRADE_BPS = 150  # at least 1.5% of equity
INTERVAL_BARS = 10
MAX_SLIPPAGE_BPS = 150
entered = False


def position_value(state, symbol):
    holding = state.positions.get(symbol)
    close = state.close(symbol)
    if holding is None or close is None:
        return 0
    return state.value(symbol, holding.qty, close)


def qty_for_value(state, symbol, quote_value):
    meta = state.symbols[symbol]
    numerator = quote_value * 10 ** (meta["qty_scale"] + meta["price_scale"])
    denominator = state.close(symbol) * 10 ** state.hello["capital"]["quote_scale"]
    return numerator // denominator


def on_batch(state, batch):
    global entered
    if state.warming_up:
        return []
    if not entered:
        available = [symbol for symbol in SYMBOLS if state.close(symbol) is not None]
        if not available:
            return []
        entered = True
        cash = state.cash
        orders = []
        for symbol in available:
            amount = min(state.equity * TARGET_BPS // 10000,
                         state.weight_room(symbol), cash)
            if amount < int(state.hello["fees"]["min_notional_quote_units"]):
                continue
            orders.append({"side": "buy", "symbol": symbol,
                           "notional_quote_units": amount,
                           "max_slippage_bps": MAX_SLIPPAGE_BPS})
            cash -= amount
        return orders

    if state.seq % INTERVAL_BARS != 0:
        return []

    orders = []
    min_notional = int(state.hello["fees"]["min_notional_quote_units"])
    min_trade = state.equity * MIN_TRADE_BPS // 10000
    available_cash = state.cash
    for symbol in SYMBOLS:
        close = state.close(symbol)
        if close is None:
            continue
        value = position_value(state, symbol)
        target = state.equity * TARGET_BPS // 10000
        drift = value - target
        abs_drift = abs(drift)
        drift_bps = abs_drift * 10000 // state.equity if state.equity else 0
        if drift_bps < BAND_BPS:
            continue
        trade_value = max(abs_drift, min_trade)
        if drift > 0:
            qty = qty_for_value(state, symbol, trade_value)
            if qty <= 0:
                continue
            # Partial-position sells must be worth at least 1 USDC at the latest close.
            if state.value(symbol, qty, close) < 1_000_000:
                continue
            orders.append({"side": "sell", "symbol": symbol, "qty": qty,
                           "max_slippage_bps": MAX_SLIPPAGE_BPS})
        else:
            room = state.weight_room(symbol)
            if trade_value > available_cash or trade_value > room:
                continue
            if trade_value < min_notional:
                continue
            orders.append({"side": "buy", "symbol": symbol,
                           "notional_quote_units": trade_value,
                           "max_slippage_bps": MAX_SLIPPAGE_BPS})
            available_cash -= trade_value
    return orders


makefun_bars.run(on_batch)
