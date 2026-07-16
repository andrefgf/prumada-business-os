"""Shared helpers for the Prumada automation stack."""
import csv
import os
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # repo root
CRM = ROOT / "crm"
OUTPUT = ROOT / "automation" / "output"
SIGNALS_CSV = OUTPUT / "signals.csv"

SIGNAL_FIELDS = ["date", "company", "signal_type", "detail", "url", "source"]

# Signal model — keep in sync with docs/11_Lead_Scoring.md
SIGNAL_POINTS = {
    "wallet_pr":        (20, 5),   # (points, decay per week)
    "chain_deploy":     (15, 4),
    "funding":          (15, 2),
    "job_posting":      (10, 0),
    "sdk_release":      (15, 5),
    "incident":         (20, 10),
    "testing_complaint": (25, 15),
    "github_active":    (5, 2),    # generic recent-activity signal
}

WALLET_KEYWORDS = [
    "wagmi", "viem", "walletconnect", "metamask", "rainbowkit", "web3modal",
    "synpress", "web3-react", "connectkit", "wallet", "signer", "eip-1193",
    "eip1193", "account-abstraction", "erc-4337", "erc4337",
]


def ensure_output() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if not SIGNALS_CSV.exists():
        with open(SIGNALS_CSV, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=SIGNAL_FIELDS).writeheader()


def read_companies() -> list[dict]:
    with open(CRM / "companies.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_companies(rows: list[dict]) -> None:
    fields = list(rows[0].keys())
    with open(CRM / "companies.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def read_signals() -> list[dict]:
    ensure_output()
    with open(SIGNALS_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def append_signals(new: list[dict]) -> int:
    """Append signals, de-duplicated on (company, signal_type, detail)."""
    ensure_output()
    existing = {(s["company"], s["signal_type"], s["detail"]) for s in read_signals()}
    added = 0
    with open(SIGNALS_CSV, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SIGNAL_FIELDS)
        for s in new:
            key = (s["company"], s["signal_type"], s["detail"])
            if key not in existing:
                w.writerow(s)
                existing.add(key)
                added += 1
    return added


def weeks_since(datestr: str) -> float:
    try:
        d = datetime.strptime(datestr.strip()[:10], "%Y-%m-%d").date()
    except (ValueError, AttributeError):
        return 999.0
    return max(0.0, (date.today() - d).days / 7.0)


def github_headers() -> dict:
    h = {"Accept": "application/vnd.github+json", "User-Agent": "prumada-business-os"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h
