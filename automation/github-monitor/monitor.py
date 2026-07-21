#!/usr/bin/env python3
"""GitHub monitor — detects buying signals from CRM companies' public repos.

For every company with a `github_org`:
  1. Checks whether the org pushed anything in the last 30 days (fit signal:
     updates `github_active_30d` in companies.csv).
  2. Searches recently-updated repos for wallet-related work (commits/PRs
     touching wagmi, viem, walletconnect, metamask, ...) → `wallet_pr` signal.

Usage:
  python monitor.py                 # full run over the CRM
  python monitor.py --limit 5      # first N companies (testing / rate limits)
  python monitor.py --org aave     # single org

Unauthenticated GitHub API allows 60 req/h — set GITHUB_TOKEN for 5000/h.
"""
import argparse
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import (WALLET_KEYWORDS, append_signals, github_headers, infer_platform,
                    is_noise, read_companies, top_paths, write_companies)

API = "https://api.github.com"


def commit_paths(org: str, repo: str, sha: str) -> list[str]:
    """Changed file paths for a commit.

    One extra API call, made only for commits that already matched a wallet
    keyword — so a handful per run, not one per commit. Worth it: the paths
    are what stop us describing a mobile Maestro suite as browser-extension
    work, or a contract read path as a signing flow.
    """
    detail = get(f"{API}/repos/{org}/{repo}/commits/{sha}")
    if not isinstance(detail, dict):
        return []
    return [f.get("filename", "") for f in (detail.get("files") or [])]


def get(url: str, **params) -> dict | list | None:
    r = requests.get(url, headers=github_headers(), params=params, timeout=20)
    if r.status_code == 403 and "rate limit" in r.text.lower():
        print("  !! GitHub rate limit hit — set GITHUB_TOKEN or wait. Stopping.")
        raise SystemExit(1)
    if r.status_code != 200:
        return None
    return r.json()


def check_org(org: str) -> tuple[bool, list[dict]]:
    """Return (active_in_30d, wallet_signals)."""
    cutoff = datetime.now(timezone.utc) - timedelta(days=30)
    repos = get(f"{API}/orgs/{org}/repos", sort="pushed", per_page=10) or []
    if isinstance(repos, dict):  # org not found / is a user
        repos = get(f"{API}/users/{org}/repos", sort="pushed", per_page=10) or []
        if isinstance(repos, dict):
            return False, []

    active = False
    signals = []
    for repo in repos[:5]:  # 5 most recently pushed repos is signal enough
        pushed = repo.get("pushed_at")
        if not pushed:
            continue
        pushed_dt = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
        if pushed_dt < cutoff:
            break  # sorted by pushed — the rest are older
        active = True
        # look for wallet-related recent commits in this repo
        commits = get(f"{API}/repos/{org}/{repo['name']}/commits",
                      since=cutoff.isoformat(), per_page=30) or []
        if isinstance(commits, dict):
            continue
        for c in commits:
            msg = (c.get("commit", {}).get("message") or "").lower().split("\n")[0]
            author_login = (c.get("author") or {}).get("login")
            if is_noise(msg, author_login):
                continue  # dependabot bump / docs / release chore — not a signal
            hit = next((kw for kw in WALLET_KEYWORDS if kw in msg), None)
            if hit:
                paths = commit_paths(org, repo["name"], c.get("sha", ""))
                signals.append({
                    "date": c["commit"]["author"]["date"][:10],
                    "company": "",  # filled by caller
                    "signal_type": "wallet_pr",
                    "detail": f"{repo['name']}: {msg[:100]} [kw:{hit}]",
                    "url": c.get("html_url", ""),
                    "source": "github-monitor",
                    "paths": top_paths(paths),
                    "platform": infer_platform(paths),
                    # Never "yes" from automation. A human opens the diff first.
                    "verified": "no",
                })
                break  # one wallet signal per repo is enough
        time.sleep(0.3)
    return active, signals


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--org", type=str, default="")
    args = ap.parse_args()

    companies = read_companies()
    todo = [c for c in companies if c.get("github_org")]
    if args.org:
        todo = [c for c in todo if c["github_org"].lower() == args.org.lower()]
    if args.limit:
        todo = todo[: args.limit]

    print(f"Checking {len(todo)} orgs…")
    all_signals = []
    for c in todo:
        org = c["github_org"]
        try:
            active, signals = check_org(org)
        except SystemExit:
            break
        except Exception as e:  # network hiccup — skip, don't die
            print(f"  {org}: error ({e})")
            continue
        c["github_active_30d"] = "yes" if active else "no"
        for s in signals:
            s["company"] = c["company"]
        all_signals.extend(signals)
        flag = "●" if active else "○"
        print(f"  {flag} {c['company']:<28} active={active} wallet_signals={len(signals)}")

    write_companies(companies)
    added = append_signals(all_signals)
    print(f"\nDone. {added} new signals → automation/output/signals.csv; "
          f"github_active_30d updated in crm/companies.csv ({date.today()})")


if __name__ == "__main__":
    main()
