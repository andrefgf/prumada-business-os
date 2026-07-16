#!/usr/bin/env python3
"""Funding monitor — scans crypto-news RSS feeds for funding announcements.

Two outputs:
  1. `funding` signals for companies already in the CRM.
  2. `output/funding_candidates.csv` — funded companies NOT in the CRM yet,
     for the weekly 10-new-companies research routine.

Usage: python monitor.py [--days 14]
"""
import argparse
import csv
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import feedparser
from dateutil import parser as dtparse

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import OUTPUT, append_signals, ensure_output, read_companies

FEEDS = [
    # Crypto/web3 news with funding coverage. Add/remove freely.
    "https://www.theblock.co/rss.xml",
    "https://cointelegraph.com/rss",
    "https://decrypt.co/feed",
    "https://blockworks.co/feed",
]

FUNDING_RE = re.compile(
    r"(raises?|raised|closes?|secures?|lands?)\s+\$?\d+(\.\d+)?\s*(m|million|b|billion)"
    r"|series\s+[a-d]\b|seed\s+(round|funding)", re.I)
WALLETISH_RE = re.compile(
    r"wallet|defi|dapp|on-?chain|account abstraction|stablecoin|dex|lending|staking", re.I)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=14)
    args = ap.parse_args()
    ensure_output()

    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)
    companies = read_companies()
    names = {c["company"].lower().split(" (")[0]: c["company"] for c in companies}

    signals, candidates = [], []
    for feed_url in FEEDS:
        print(f"Scanning {feed_url} …")
        try:
            feed = feedparser.parse(feed_url)
        except Exception as e:
            print(f"  !! failed: {e}")
            continue
        for entry in feed.entries:
            title = entry.get("title", "")
            if not FUNDING_RE.search(title):
                continue
            try:
                pub = dtparse.parse(entry.get("published", "")).astimezone(timezone.utc)
            except (ValueError, TypeError):
                continue
            if pub < cutoff:
                continue
            pubdate = pub.date().isoformat()
            link = entry.get("link", "")
            matched = next((full for key, full in names.items() if key and key in title.lower()), None)
            if matched:
                signals.append({
                    "date": pubdate, "company": matched, "signal_type": "funding",
                    "detail": title[:120], "url": link, "source": "funding-monitor",
                })
            elif WALLETISH_RE.search(title):
                candidates.append({"date": pubdate, "headline": title, "url": link})

    added = append_signals(signals)

    cand_file = OUTPUT / "funding_candidates.csv"
    seen = set()
    if cand_file.exists():
        with open(cand_file, newline="", encoding="utf-8") as f:
            seen = {r["headline"] for r in csv.DictReader(f)}
    new_cands = [c for c in candidates if c["headline"] not in seen]
    write_header = not cand_file.exists()
    with open(cand_file, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date", "headline", "url"])
        if write_header:
            w.writeheader()
        w.writerows(new_cands)

    print(f"\nDone. {added} funding signals for CRM companies; "
          f"{len(new_cands)} new candidates → {cand_file.name}")


if __name__ == "__main__":
    main()
