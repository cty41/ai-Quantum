"""Offline 30-calendar-day ATM volatility from European call/put midpoints."""
from datetime import time
from math import erf, exp, isfinite, log, sqrt


def atm_iv(strike, call, put, days, rate=0):
    """Use forward parity and invert the Black forward call price."""
    if not all(isfinite(x) and x > 0 for x in (strike, call, put, days)):
        raise ValueError("invalid option inputs")
    if not isfinite(rate):
        raise ValueError("invalid rate")
    year = days / 365
    discount = exp(-rate * year)
    forward = strike + (call - put) / discount
    if forward <= 0 or not max(call - put, 0) < call < discount * forward:
        raise ValueError("option violates parity bounds")

    def price(vol):
        width = vol * sqrt(year)
        d1 = log(forward / strike) / width + width / 2
        return discount * (forward * (1 + erf(d1 / sqrt(2))) -
                           strike * (1 + erf((d1 - width) / sqrt(2)))) / 2

    low, high = 0.0, 8.0
    if price(high) < call:
        raise ValueError("implied volatility outside solver bounds")
    for _ in range(60):
        mid = (low + high) / 2
        if price(mid) < call:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def constant_month(near_days, near_iv, far_days, far_iv):
    if not 0 < near_days <= 30 <= far_days or far_days <= near_days:
        raise ValueError("expiries must bracket 30 calendar days")
    if not all(isfinite(iv) and iv > 0 for iv in (near_iv, far_iv)):
        raise ValueError("missing volatility")
    weight = (30 - near_days) / (far_days - near_days)
    variance = (1 - weight) * near_days * near_iv**2 + weight * far_days * far_iv**2
    return sqrt(variance / 30)


def market_direction(previous, current):
    """Order: two annualized IVs, advancing fraction, new-low fraction."""
    if previous is None or current is None or len(previous) != 4 or len(current) != 4:
        return "检查不完整"
    if any(x is None or not isfinite(x) for values in (previous, current) for x in values):
        return "检查不完整"
    for first_iv, second_iv, advancing, new_lows in (previous, current):
        if min(first_iv, second_iv) <= 0 or not (0 <= advancing <= 1 and 0 <= new_lows <= 1):
            return "检查不完整"
    differences = [b - a for a, b in zip(previous, current)]
    stress = [differences[0], differences[1], -differences[2], differences[3]]
    if all(change > 0 for change in stress):
        return "市场转弱"
    if all(change < 0 for change in stress):
        return "市场改善"
    return "市场指标方向不一或持平"


def annotate_alert(alert_key, level, previous, current):
    """Preserve an existing event and its deduplication key."""
    direction = market_direction(previous, current)
    if direction == "市场转弱" and level in ("接近", "确认"):
        direction += "，与个股修复分歧"
    return alert_key, level, direction


def same_session_window(earlier, later, tolerance_seconds=30):
    """Naive timestamps in Asia/Shanghai. Never span lunch or a date change."""
    if earlier.date() != later.date():
        return False
    sessions = ((time(9, 30), time(11, 30)), (time(13), time(15)))
    in_session = any(start <= earlier.time() <= later.time() <= end
                     for start, end in sessions)
    return in_session and abs((later - earlier).total_seconds() - 600) <= tolerance_seconds
