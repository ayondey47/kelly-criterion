import math

import pytest

from kellykit import kelly_bet, kelly_continuous, fractional_kelly, expected_log_growth


def test_even_money_60_40():
    # p=0.6, b=1 => f* = 0.6 - 0.4/1 = 0.20.
    assert kelly_bet(0.6, 1.0) == pytest.approx(0.20)


def test_favourable_odds():
    # p=0.5, b=2 => f* = 0.5 - 0.5/2 = 0.25.
    assert kelly_bet(0.5, 2.0) == pytest.approx(0.25)


def test_no_edge_clamped_to_zero():
    # p=0.4, b=1 => negative edge => 0.
    assert kelly_bet(0.4, 1.0) == 0.0


def test_certain_win_bets_everything():
    assert kelly_bet(1.0, 1.0) == pytest.approx(1.0)


def test_kelly_bet_validation():
    with pytest.raises(ValueError):
        kelly_bet(1.5, 1.0)
    with pytest.raises(ValueError):
        kelly_bet(0.5, 0)


def test_continuous_kelly():
    # (0.08 - 0.02) / 0.04 = 1.5x leverage.
    assert kelly_continuous(0.08, 0.04, 0.02) == pytest.approx(1.5)


def test_continuous_negative_edge_is_short():
    assert kelly_continuous(-0.01, 0.04, 0.02) < 0


def test_continuous_zero_variance_rejected():
    with pytest.raises(ValueError):
        kelly_continuous(0.05, 0.0)


def test_fractional_kelly_half():
    assert fractional_kelly(0.20, 0.5) == pytest.approx(0.10)


def test_fractional_kelly_validation():
    with pytest.raises(ValueError):
        fractional_kelly(0.2, -1)


def test_kelly_maximises_log_growth():
    # The full-Kelly fraction should beat neighbouring fractions on E[log W].
    p, b = 0.6, 1.0
    f_star = kelly_bet(p, b)            # 0.20
    g_star = expected_log_growth(p, b, f_star)
    for f in (0.10, 0.15, 0.25, 0.30):
        assert expected_log_growth(p, b, f) <= g_star + 1e-12


def test_expected_log_growth_zero_bet_is_zero():
    assert expected_log_growth(0.6, 1.0, 0.0) == pytest.approx(0.0)


def test_expected_log_growth_validation():
    with pytest.raises(ValueError):
        expected_log_growth(0.6, 1.0, 1.0)   # fraction must be < 1
    with pytest.raises(ValueError):
        expected_log_growth(1.2, 1.0, 0.2)
