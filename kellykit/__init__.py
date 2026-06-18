"""kellykit — dependency-free Kelly criterion position sizing.

Optimal bet/position fraction for a discrete bet, the continuous (mean/variance)
Kelly fraction for investing, fractional-Kelly sizing, and the expected
log-growth rate of a bet.
"""
from .kelly import (
    kelly_bet,
    kelly_continuous,
    fractional_kelly,
    expected_log_growth,
)

__all__ = [
    "kelly_bet",
    "kelly_continuous",
    "fractional_kelly",
    "expected_log_growth",
]
