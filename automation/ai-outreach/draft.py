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

# Templates are SCAFFOLDS, not messages. They assemble a warm frame and a safe
# question; the substance has to be a real observation you can reproduce. That
# split is deliberate — a tool that generates technical claims will eventually
# generate a wrong one, and a wrong public claim costs more than the outreach
# is worth. See private/16_Writing_Voice.md for the voice rules these encode.
TEMPLATES = {
    "linkedin": """Hey {first_name}, hope things are good over there.

Bit of a random question, but you're probably the right person to ask. I saw
{signal_ref}.

[YOUR OBSERVATION — one thing you actually reproduced in your own harness that
touches the same surface. Something you could show them. NOT a claim about
their code.]

Have you run into anything like that, or does it just not come up for you? I
honestly can't tell yet how much of it is specific to my setup.""",
    "email": """Subject: {signal_short}

Hi {first_name},

Saw {signal_ref}, which is what prompted this.

[YOUR OBSERVATION — verified, reproducible, and yours. Not a claim about their
code. If you don't have one, don't send this.]

[ONE plain question. Give them an easy honest out — "or does it just not come
up at your end?" — so a no still keeps the conversation alive.]

André Guerra
Prumada — wallet flows, verified on-chain""",
}

SYSTEM_PROMPT = """You draft a FIRST-TOUCH LinkedIn DM or email for André
Guerra (Prumada), a solo engineer who tests wallet-driven dApp flows with real
wallets on real chains, no mocks.

HARD RULES — breaking any one of these makes the draft unusable:
* NEVER invent a technical finding, bug, or claim about the recipient's code or
  product. If the context gives you no verified observation, emit a clearly
  marked [OBSERVATION NEEDED] placeholder instead. Fabricating a finding is the
  worst possible failure here — it has already cost a public retraction once.
* No pricing, no rates, no packages, no figures.
* No links of any kind.
* No meeting or call request. Not "worth 20 minutes", not "open to a chat".
* Never state that you are not selling. Announcing it is what selling sounds
  like.

VOICE — a message to a peer, not to a prospect:
* Open warm and short: "Hey <name>, hope things are good." Then get to it.
* Never open with the name followed by a dash.
* Contractions always. Write it the way you would say it out loud.
* Uneven rhythm is good. Fragments are fine. Three short paragraphs maximum.
* Use the idiom engineers actually use. No marketing register at all.
* Admit what you do not know, casually: "I can't tell yet whether..."
* Exactly ONE question, plainly asked. Never an either/or pair — those read as
  leading and imply the recipient's work is deficient.
* Give them an easy honest out, e.g. "or does it just not come up for you?"
* Warm, not matey. No exclamation stacking, no emoji, no "quick one for ya".

Under 120 words. UK/EU English."""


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
