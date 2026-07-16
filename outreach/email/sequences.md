# Email Sequences

Plain text, individual sends, one link max, ≤120 words. Subject = their artifact, never ours.

## E0 — Signal email (day 0)

**Subject:** `{their repo/PR/release, e.g. "interface#4821 — wagmi v2 migration"}`

> Hi {first_name},
>
> Saw {concrete signal + date}.
>
> One question: when that shipped, what verified the wallet flow end-to-end — a real wallet extension, or a mocked provider?
>
> I ask because that's the layer where UI bugs cost users gas (and occasionally funds), and it's the layer most suites skip — mine included, until I built one that doesn't: {repo link}. Every transaction really signed, really settled, asserted from the chain.
>
> If {company} has this covered, genuinely glad — and curious how.
>
> André Guerra — Prumada · Wallet flows, verified on-chain.

## E1 — Reply-bump (day 4, same thread)

> {first_name} — one more data point since I wrote: {new specific observation about their stack — e.g. "your Playwright config runs projects headed-only, which usually means the wallet suite can't survive CI"}.
>
> Happy to share what the headless failure modes look like if useful.

## E2 — Breakup (day 10, same thread)

> Closing the loop — timing's clearly off, and that's fine.
>
> If a wallet-flow regression ever reaches users, the failure-mode catalog is public: {repo}. It'll save whoever debugs it a week.
>
> Good luck with {thing they're shipping}.

## Deliverability & compliance

- Individual sends from the real mailbox (no bulk tools at this volume — better deliverability AND legally cleaner).
- B2B legitimate interest under GDPR: business context only, company addresses, immediate opt-out honored, no tracking pixels.
- Find addresses via company site/GitHub commits (public sources); log source in leads.csv.

## Post-reply routing

Positive → propose 20-min call, offer 2 slots, calendar link second message (not first).
Neutral ("we're fine") → "What does the suite mock?" (the one follow-up that reopens half of these.)
Negative → thank, ask referral, dormant.
