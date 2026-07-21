#!/usr/bin/env python3
"""AI outreach drafter — turns a scored lead + its freshest signal into a draft touch.

Two modes:
  * template (default, offline): fills the matching template from outreach/
  * --ai: sends context to Claude for a fully personalized draft
          (requires ANTHROPIC_API_KEY; uses the cheap haiku model)

Drafts land in automation/output/drafts/ — ALWAYS review and humanize before
sending. Nothing is ever sent automatically; that's a feature, not a gap.

Usage:
  python draft.py --company "Acme Protocol" --channel linkedin
  python draft.py --company "Aave Labs" --channel email --ai
"""
import argparse
import os
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import OUTPUT, read_companies, read_signals

REPO = "https://github.com/andrefgf/defi-wallet-e2e"

TEMPLATES = {
    "linkedin": """Hi {first_name} — saw {signal_ref}.

That kind of change is exactly where wallet-flow tests break silently (popup
races, network-switch paths, the approve+action double transaction). Curious:
is your E2E suite driving a real wallet, or mocking window.ethereum?

Not selling anything in this message — I published how we test the full
lending lifecycle against a real MetaMask here if useful: {repo}""",
    "email": """Subject: {signal_short} — one question

Hi {first_name},

Saw {signal_ref}.

One question: when that shipped, did anything verify the wallet flow
end-to-end with a real wallet — or does the suite mock the provider?

I ask because that's the layer where UI bugs cost users gas (or funds), and
it's the layer most suites skip. I test exactly this — real MetaMask, real
chain, assertions read back from the node: {repo}

Worth 20 minutes this week?

André Guerra — Prumada
Wallet flows, verified on-chain.""",
}

SYSTEM_PROMPT = """You draft first-touch outreach for Prumada, a solo Web3 QA
specialist who tests wallet-driven dApp flows with REAL wallets on REAL chains
(no mocks). Voice: engineer-to-engineer, specific, zero marketing fluff, no
flattery. Hard rules: reference the provided signal concretely; one question;
under 120 words; no links except the provided repo; never claim experience we
don't have; UK/EU English."""


def template_draft(channel: str, company: dict, signal: dict | None) -> str:
    signal_ref = (f"{signal['detail']} ({signal['date']})" if signal
                  else f"your recent work at {company['company']}")
    return TEMPLATES[channel].format(
        first_name="{first_name}",
        signal_ref=signal_ref,
        signal_short=(signal["detail"][:50] if signal else company["company"]),
        repo=REPO,
    )


def ai_draft(channel: str, company: dict, signal: dict | None) -> str:
    import requests
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise SystemExit("--ai requires ANTHROPIC_API_KEY")
    context = (f"Channel: {channel}\nCompany: {company['company']} "
               f"({company.get('category')}, segment {company.get('segment')})\n"
               f"Wallet stack: {company.get('wallet_stack')}\n"
               f"Signal: {signal['detail'] if signal else 'none — use company category'} "
               f"on {signal['date'] if signal else ''}\n"
               f"Our proof repo: {REPO}\n"
               f"Recipient first name placeholder: {{first_name}}")
    r = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={"x-api-key": key, "anthropic-version": "2023-06-01",
                 "content-type": "application/json"},
        json={"model": "claude-haiku-4-5-20251001", "max_tokens": 500,
              "system": SYSTEM_PROMPT,
              "messages": [{"role": "user", "content": context}]},
        timeout=60)
    r.raise_for_status()
    return r.json()["content"][0]["text"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--company", required=True)
    ap.add_argument("--channel", choices=["linkedin", "email"], default="linkedin")
    ap.add_argument("--ai", action="store_true")
    args = ap.parse_args()

    companies = {c["company"].lower(): c for c in read_companies()}
    company = companies.get(args.company.lower())
    if not company:
        matches = [c for k, c in companies.items() if args.company.lower() in k]
        if len(matches) == 1:
            company = matches[0]
        else:
            raise SystemExit(f"Company not found in CRM: {args.company}")

    sigs = [s for s in read_signals() if s["company"] == company["company"]]
    signal = max(sigs, key=lambda s: s["date"]) if sigs else None
    if not signal:
        print("!! No signal on file — docs/07_Outbound.md says don't touch without one.\n"
              "   Drafting anyway with a generic hook; find a real signal before sending.")

    draft = ai_draft(args.channel, company, signal) if args.ai \
        else template_draft(args.channel, company, signal)

    outdir = OUTPUT / "drafts"
    outdir.mkdir(parents=True, exist_ok=True)
    slug = company["company"].lower().replace(" ", "-").replace("(", "").replace(")", "")
    path = outdir / f"{date.today()}_{slug}_{args.channel}.md"
    path.write_text(draft, encoding="utf-8")
    print(f"\n--- draft ---\n{draft}\n-------------\nSaved to {path}")
    print("Review, personalize {first_name}, and send manually.")


if __name__ == "__main__":
    main()
