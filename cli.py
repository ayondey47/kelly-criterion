#!/usr/bin/env python3
"""Command-line interface for kellykit.

    python cli.py bet --win-prob 0.6 --odds 1.0          # discrete bet
    python cli.py bet --win-prob 0.6 --odds 1.0 --fraction 0.5
    python cli.py invest --mean 0.08 --variance 0.04 --rf 0.02
"""
import argparse

from kellykit import kelly_bet, kelly_continuous, fractional_kelly, expected_log_growth


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Kelly criterion position sizing.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_bet = sub.add_parser("bet", help="discrete bet sizing")
    p_bet.add_argument("--win-prob", type=float, required=True)
    p_bet.add_argument("--odds", type=float, required=True, help="net win/loss ratio b")
    p_bet.add_argument("--fraction", type=float, default=1.0,
                       help="fractional Kelly multiplier (0.5 = half-Kelly)")

    p_inv = sub.add_parser("invest", help="continuous (mean/variance) sizing")
    p_inv.add_argument("--mean", type=float, required=True, help="expected return")
    p_inv.add_argument("--variance", type=float, required=True)
    p_inv.add_argument("--rf", type=float, default=0.0, help="risk-free rate")
    p_inv.add_argument("--fraction", type=float, default=1.0)

    args = parser.parse_args(argv)

    if args.cmd == "bet":
        full = kelly_bet(args.win_prob, args.odds)
        sized = fractional_kelly(full, args.fraction)
        print(f"Full Kelly:       {full * 100:.2f}% of bankroll")
        if args.fraction != 1.0:
            print(f"Fractional ({args.fraction:g}x): {sized * 100:.2f}%")
        if full > 0:
            growth = expected_log_growth(args.win_prob, args.odds, full)
            print(f"Expected log-growth per bet: {growth:.5f}")
        else:
            print("No edge — Kelly says don't bet.")
    elif args.cmd == "invest":
        full = kelly_continuous(args.mean, args.variance, args.rf)
        sized = fractional_kelly(full, args.fraction)
        print(f"Full Kelly leverage:  {full:.3f}x")
        if args.fraction != 1.0:
            print(f"Fractional ({args.fraction:g}x): {sized:.3f}x")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
