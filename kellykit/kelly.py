"""Kelly criterion sizing.

The Kelly fraction maximises the expected logarithm of wealth — the bet size
that maximises long-run growth. It is aggressive; many practitioners use a
fraction of it ("half-Kelly") to cut volatility.
"""
from __future__ import annotations

import math


def kelly_bet(win_prob: float, win_loss_ratio: float) -> float:
    """Kelly fraction for a discrete bet.

    win_prob:        probability of winning, in [0, 1]
    win_loss_ratio:  net odds b — you win ``b`` per 1 staked on a win, lose the
                     1 stake on a loss (b = 1 is even money).

    Returns the fraction of the bankroll to wager: ``f* = p - (1 - p) / b``.
    A non-positive result means the bet has no edge — don't bet (clamped to 0).
    """
    if not 0.0 <= win_prob <= 1.0:
        raise ValueError("win_prob must be between 0 and 1")
    if win_loss_ratio <= 0:
        raise ValueError("win_loss_ratio must be positive")
    lose_prob = 1.0 - win_prob
    f = win_prob - lose_prob / win_loss_ratio
    return max(0.0, f)


def kelly_continuous(expected_return: float, variance: float, risk_free: float = 0.0) -> float:
    """Continuous Kelly fraction for an investment.

    ``f* = (expected_return - risk_free) / variance`` — the optimal leverage
    given a return's mean and variance. May exceed 1.0 (leverage) or be negative
    (short); it is returned unclamped so the caller can decide.
    """
    if variance <= 0:
        raise ValueError("variance must be positive")
    return (expected_return - risk_free) / variance


def fractional_kelly(full_kelly: float, fraction: float = 0.5) -> float:
    """Scale a full-Kelly fraction (e.g. 0.5 for half-Kelly)."""
    if fraction < 0:
        raise ValueError("fraction cannot be negative")
    return full_kelly * fraction


def expected_log_growth(win_prob: float, win_loss_ratio: float, bet_fraction: float) -> float:
    """Expected log-growth per bet when wagering *bet_fraction* of bankroll.

    ``E[ln(W)] = p·ln(1 + f·b) + (1-p)·ln(1 - f)``. The Kelly fraction is the
    ``bet_fraction`` that maximises this quantity.
    """
    if not 0.0 <= win_prob <= 1.0:
        raise ValueError("win_prob must be between 0 and 1")
    if win_loss_ratio <= 0:
        raise ValueError("win_loss_ratio must be positive")
    if not 0.0 <= bet_fraction < 1.0:
        raise ValueError("bet_fraction must be in [0, 1)")
    lose_prob = 1.0 - win_prob
    return (win_prob * math.log(1 + bet_fraction * win_loss_ratio)
            + lose_prob * math.log(1 - bet_fraction))
