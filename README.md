# Kelly Criterion

[![tests](https://github.com/ayondey47/kelly-criterion/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/kelly-criterion/actions/workflows/tests.yml)

A dependency-free **Kelly criterion** position-sizing tool. Computes the optimal
fraction of bankroll for a discrete bet, the continuous (mean/variance) Kelly
fraction for an investment, fractional-Kelly sizing, and the expected
log-growth rate that Kelly maximises.

## Install

Python 3.10+ standard library only.

```bash
git clone https://github.com/ayondey47/kelly-criterion.git
cd kelly-criterion
```

## Usage

```bash
# Discrete bet: 60% win prob at even money, sized at half-Kelly
python cli.py bet --win-prob 0.6 --odds 1.0 --fraction 0.5
#   Full Kelly:       20.00% of bankroll
#   Fractional (0.5x): 10.00%
#   Expected log-growth per bet: 0.02014

# Investment: 8% expected return, 0.04 variance, 2% risk-free
python cli.py invest --mean 0.08 --variance 0.04 --rf 0.02
#   Full Kelly leverage:  1.500x
```

`--odds` is the net win/loss ratio `b` (even money = 1). The discrete fraction
is `f* = p − (1−p)/b`, clamped to 0 when there's no edge.

## Library use

```python
from kellykit import kelly_bet, kelly_continuous, fractional_kelly, expected_log_growth

kelly_bet(0.6, 1.0)                  # 0.20  (bet 20% of bankroll)
fractional_kelly(0.20, 0.5)          # 0.10  (half-Kelly)
kelly_continuous(0.08, 0.04, 0.02)   # 1.5   (1.5x leverage)
expected_log_growth(0.6, 1.0, 0.20)  # growth rate at the Kelly fraction
```

> Full Kelly maximises long-run growth but is volatile; many practitioners use
> half-Kelly. The continuous fraction can exceed 1 (leverage) or go negative
> (short) and is returned unclamped.

## Tests

```bash
python -m pytest
```

13 tests verify the classic results (60/40 even money → 20%, 2-to-1 → 25%),
the no-edge clamp, continuous Kelly leverage and negative-edge shorting, and —
crucially — that the full-Kelly fraction beats neighbouring fractions on
expected log-growth, plus input validation.

## License

MIT — see [LICENSE](LICENSE).
