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


def signal_score(company: str, signals: list[dict]) -> tuple[int, dict | None]:
    """Score, plus the most recent signal ITSELF — not a 60-char summary of it.

    This used to return `f'{signal_type}: {detail[:60]}'` and nothing else. That
    one line cost a day's work on 2026-08-04.

    `github-monitor` records `verified: "no"` on every signal it emits, with the
    comment *"Never 'yes' from automation. A human opens the diff first."* It also
    records the changed file `paths` and an inferred `platform`, specifically so
    nobody mistakes a contracts commit for a signing flow.

    All three were dropped here. What reached `companies.csv` was a bare string
    that read like an established fact, and it was trusted as one — four of the
    top seven "wallet_pr" signals turned out to be a ZK-proof repo, deployment
    tooling, a contracts payout change and a docs edit. The classifier was never
    the problem. The honesty flag was, because it was discarded on the way out.

    Return the whole signal and let the caller decide what to keep.
    """
    total, last = 0.0, None
    for sig in signals:
        if sig["company"] != company:
            continue
        pts, decay = SIGNAL_POINTS.get(sig["signal_type"], (5, 5))
        total += max(0.0, pts - decay * weeks_since(sig["date"]))
        if last is None or sig["date"] >= last["date"]:
            last = sig
    return min(int(round(total)), 50), last


ACQUIRED_MARKERS = ("acquired", "acqui-hire", "absorbed by")


def event_score(c: dict) -> tuple[int, str]:
    """Time-sensitive corporate facts. Range −20..+20, added to the total.

    Deliberately separate from fit. Fit answers "are they the right shape and
    can they pay" — a slow-moving structural question. This answers "is now
    the moment", which is not structural at all.

    Why it had to exist: fit_score caps at 50 and awards a flat +10 for
    "funded at all", so a nine-figure round closed last month and a small
    seed from three years ago score identically. Any company already at the
    cap has nowhere for a fresh raise to register, and the largest raises
    land on exactly the companies most likely to be at the cap already.

    The negative half matters just as much. An acquired company keeps every
    structural marker that made it attractive — headcount, stack, shipping
    cadence — while the thing that actually decides a small engagement, the
    length of the approval chain, changes completely. Nothing in fit_score
    can see that, so acquisitions have to be priced in explicitly.
    """
    stage = (c.get("funding_stage") or "").lower()
    status = (c.get("status") or "").lower()
    if any(m in stage or m in status for m in ACQUIRED_MARKERS):
        return -15, "acquired — expect procurement, not a fast yes"

    weeks = weeks_since(c.get("funding_date") or "")
    if weeks >= 900:  # unparseable / absent
        return 0, ""

    try:
        musd = float(c.get("funding_amount_musd") or 0)
    except ValueError:
        musd = 0.0

    base = 18 if musd >= 50 else 12 if musd >= 10 else 8
    months = weeks / 4.35
    if months <= 6:
        return base, f"raised ${musd:g}M ~{months:.0f}mo ago — capital is fresh"
    if months <= 18:
        return round(base / 2), f"raised ${musd:g}M ~{months:.0f}mo ago — still spending"
    return 0, ""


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
        s, last = signal_score(c["company"], signals)
        e, why = event_score(c)
        c["fit_score"], c["signal_score"] = str(f), str(s)
        c["event_score"], c["event_reason"] = str(e), why
        c["total_score"] = str(f + s + e)
        c["band"] = band(f + s + e)

        if last:
            sdate = last["date"]
            # A NEW signal invalidates any human verdict on the OLD one. Clearing
            # it is the point: a stale "yes, this is wallet-layer" attached to a
            # different commit is exactly the kind of quiet wrongness that does
            # not announce itself.
            if (c.get("last_signal_date") or "") != sdate:
                c["signal_is_wallet_layer"] = ""

            c["last_signal"] = f'{last["signal_type"]}: {last["detail"][:60]}'
            c["last_signal_date"] = sdate
            # Carried through, not discarded. The monitor never claims a signal is
            # verified; the CRM must not imply otherwise.
            c["last_signal_verified"] = last.get("verified", "no")
            c["last_signal_paths"] = last.get("paths", "")
            c["last_signal_platform"] = last.get("platform", "")
            c["last_signal_url"] = last.get("url", "")

    write_companies(companies)

    ranked = sorted(companies, key=lambda c: int(c.get("total_score") or 0), reverse=True)
    print(f"{'#':>2}  {'Company':<24} {'Seg':<4} {'Fit':>3} {'Sig':>3} {'Evt':>4} {'Tot':>3}  "
          f"Band   Why now / last signal")
    print("-" * 118)
    for i, c in enumerate(ranked[: args.top], 1):
        note = c.get("event_reason") or (c.get("last_signal") or "")
        print(f"{i:>2}  {c['company'][:24]:<24} {c.get('segment',''):<4} "
              f"{c['fit_score']:>3} {c['signal_score']:>3} {c.get('event_score','0'):>4} "
              f"{c['total_score']:>3}  {c['band']:<6} {note[:44]}")
    n_action = sum(1 for c in companies if int(c.get("total_score") or 0) >= 60)
    print(f"\n{n_action} companies at/above the contact threshold (60). "
          f"Scores written back to crm/companies.csv.")


if __name__ == "__main__":
    main()
