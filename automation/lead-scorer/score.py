#!/usr/bin/env python3
"""Lead scorer — applies docs/11_Lead_Scoring.md to crm/companies.csv.

Fit score (0–50) from CRM fields + Signal score (0–50, time-decayed) from
automation/output/signals.csv. Writes scores back into companies.csv and
prints the top-20 action list.

Usage: python score.py [--top 20]
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import SIGNAL_POINTS, read_companies, read_signals, weeks_since, write_companies

WALLET_STACK_KEYWORDS = ("wagmi", "viem", "walletconnect", "web3modal", "rainbowkit", "metamask")


def fit_score(c: dict) -> int:
    s = 0
    seg = (c.get("segment") or "").upper()
    if seg.startswith(("A", "B")):
        s += 15
    elif seg.startswith(("C", "D")):
        s += 8
    if (c.get("funding_last_24mo") or "").lower() == "yes" or \
       (c.get("funding_stage") or "").lower() in ("public", "corporate", "established"):
        s += 10
    try:
        eng = int(c.get("est_engineers") or 0)
    except ValueError:
        eng = 0
    if 5 <= eng <= 50:
        s += 10
    elif eng > 50:
        s += 5
    if (c.get("github_active_30d") or "").lower() == "yes":
        s += 10
    stack = (c.get("wallet_stack") or "").lower()
    if any(kw in stack for kw in WALLET_STACK_KEYWORDS):
        s += 5
    return min(s, 50)


def signal_score(company: str, signals: list[dict]) -> tuple[int, str, str]:
    total, last_detail, last_date = 0.0, "", ""
    for sig in signals:
        if sig["company"] != company:
            continue
        pts, decay = SIGNAL_POINTS.get(sig["signal_type"], (5, 5))
        val = max(0.0, pts - decay * weeks_since(sig["date"]))
        total += val
        if sig["date"] >= last_date:
            last_date, last_detail = sig["date"], f'{sig["signal_type"]}: {sig["detail"][:60]}'
    return min(int(round(total)), 50), last_detail, last_date


def band(score: int) -> str:
    if score >= 80:
        return "hot"
    if score >= 60:
        return "warm"
    if score >= 40:
        return "watch"
    return "cold"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=20)
    args = ap.parse_args()

    companies = read_companies()
    signals = read_signals()

    for c in companies:
        if (c.get("status") or "").lower() == "dq":
            c["fit_score"] = c["signal_score"] = c["total_score"] = "0"
            c["band"] = "dq"
            continue
        f = fit_score(c)
        s, detail, sdate = signal_score(c["company"], signals)
        c["fit_score"], c["signal_score"] = str(f), str(s)
        c["total_score"] = str(f + s)
        c["band"] = band(f + s)
        if detail:
            c["last_signal"], c["last_signal_date"] = detail, sdate

    write_companies(companies)

    ranked = sorted(companies, key=lambda c: int(c.get("total_score") or 0), reverse=True)
    print(f"{'#':>2}  {'Company':<28} {'Seg':<4} {'Fit':>3} {'Sig':>3} {'Tot':>3}  Band   Last signal")
    print("-" * 100)
    for i, c in enumerate(ranked[: args.top], 1):
        print(f"{i:>2}  {c['company'][:28]:<28} {c.get('segment',''):<4} "
              f"{c['fit_score']:>3} {c['signal_score']:>3} {c['total_score']:>3}  "
              f"{c['band']:<6} {(c.get('last_signal') or '')[:40]}")
    n_action = sum(1 for c in companies if int(c.get("total_score") or 0) >= 60)
    print(f"\n{n_action} companies at/above the contact threshold (60). "
          f"Scores written back to crm/companies.csv.")


if __name__ == "__main__":
    main()
