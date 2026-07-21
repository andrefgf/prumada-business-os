"""Shared helpers for the Prumada automation stack."""
import csv
import os
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # repo root
CRM = ROOT / "crm"
OUTPUT = ROOT / "automation" / "output"
SIGNALS_CSV = OUTPUT / "signals.csv"

SIGNAL_FIELDS = ["date", "company", "signal_type", "detail", "url", "source",
                 "paths", "platform", "verified"]

# --- Why `paths`, `platform` and `verified` exist -------------------------
# A commit title says what someone typed. The changed paths say what they
# actually touched, and the two disagree more often than you would expect.
#
# Two failure modes seen in practice, both from title-only classification:
#
#   1. A title naming a token-approval primitive read as a *signing* change.
#      The diff was a contract read path that never touched a signature.
#
#   2. A title reading "E2E tests for WalletConnect" classified as browser-
#      extension work. The diff was a mobile test suite on a different
#      runner entirely.
#
# In both cases the keyword matched, the classification was wrong, and the
# error was only visible in the diff. `verified` therefore stays "no" until
# a human has opened it — nothing with verified=no is fit to act on.
# -------------------------------------------------------------------------

PLATFORM_MARKERS = (
    ("mobile",    ("apps/mobile", "/ios/", "/android/", ".maestro", "react-native",
                   "/expo/", ".swift", ".kt")),
    ("web",       ("apps/web", "/pages/", "/components/", ".tsx", ".jsx", "/hooks/")),
    ("contracts", ("/contracts/", ".sol", "/foundry", "/hardhat")),
    ("sdk",       ("/sdk", "packages/", "/src/lib/", "/clients/")),
    ("ci",        (".github/workflows", "/ci/", "dockerfile", ".yml", ".yaml")),
)


def infer_platform(paths: list[str]) -> str:
    """Best-effort platform label from changed file paths.

    Deliberately returns *all* matches joined, not a single guess — a commit
    touching both apps/mobile and packages/ is genuinely both, and collapsing
    that to one label is how mis-framing happens in the first place.
    """
    if not paths:
        return "unknown"
    low = [p.lower() for p in paths]
    hits = [name for name, markers in PLATFORM_MARKERS
            if any(m in p for p in low for m in markers)]
    return "+".join(hits) if hits else "other"


def top_paths(paths: list[str], n: int = 4) -> str:
    """The distinct leading directories touched — the cheapest honest context."""
    prefixes, seen = [], set()
    for p in paths:
        parts = p.split("/")
        prefix = "/".join(parts[:3]) if len(parts) > 3 else p
        if prefix not in seen:
            seen.add(prefix)
            prefixes.append(prefix)
    return "; ".join(prefixes[:n])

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

# Commits that mention a wallet keyword but are NOT buying signals.
# Citing one of these in outreach says "I grep commit messages" out loud —
# it burns the credibility the whole signal-based approach depends on.
NOISE_PREFIXES = ("build(deps", "chore(deps", "docs:", "docs(")
NOISE_SUBSTRINGS = (
    "bump ",                 # dependabot-style dependency bumps
    "dependabot",
    "update dependency",
    "upgrade dependency",
    "merge branch",
    "version packages",      # changesets release bot
    "release v",
    "add trailing newline",
)
NOISE_AUTHORS = ("dependabot[bot]", "renovate[bot]", "github-actions[bot]")


def is_noise(message: str, author_login: str | None = None) -> bool:
    """True if a wallet-keyword commit is mechanical rather than a real signal."""
    if author_login and author_login.lower() in NOISE_AUTHORS:
        return True
    msg = (message or "").strip().lower()
    if msg.startswith(NOISE_PREFIXES):
        return True
    return any(s in msg for s in NOISE_SUBSTRINGS)


def ensure_output() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if not SIGNALS_CSV.exists():
        with open(SIGNALS_CSV, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=SIGNAL_FIELDS).writeheader()
        return

    # Migrate an older signals.csv in place when new columns are introduced.
    with open(SIGNALS_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        if all(col in header for col in SIGNAL_FIELDS):
            return
        rows = list(reader)
    for r in rows:
        r.setdefault("paths", "")
        r.setdefault("platform", "unknown")
        # Everything captured before the migration was title-only, so it is
        # unverified by definition — including rows already used in outreach.
        r["verified"] = r.get("verified") or "no"
    with open(SIGNALS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SIGNAL_FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"  (migrated signals.csv → {len(SIGNAL_FIELDS)} columns, "
          f"{len(rows)} existing rows marked verified=no)")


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
