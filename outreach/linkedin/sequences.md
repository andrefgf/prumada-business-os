# LinkedIn Sequences

System in `docs/07_Outbound.md`. Rules: every message references a dated signal; no pitch before T2; personalize every send — these are skeletons, not mail-merge.

## T0 — Connection request
Default: **no note** (higher accept rate). Note only when the signal is exceptional:
> Saw the {repo}/{release} work on {signal_topic} — I test exactly that layer (real-wallet E2E). Would like to follow your work.

## T1 — Signal message (after accept, ~day 2)

**Variant: wallet-related PR / dependency migration**
> Hi {first_name} — noticed {company} merged the {detail, e.g. "wagmi v2 migration"} last {day}.
>
> Those migrations are where connect-flow tests break silently: the connector events change, and suites that mock window.ethereum stay green while the real flow 404s.
>
> Genuine question, not a pitch: is your E2E currently driving a real wallet extension, or mocking the provider?

**Variant: new chain/market deployment**
> Hi {first_name} — congrats on shipping {company} on {chain}.
>
> New chain = new add-network/switch-network handshakes, and that's statistically the least-tested path in any dApp (it's the first thing that broke when I built a public suite against Aave on Base Sepolia).
>
> How are you covering the network-switch flows — real wallet or mocked?

**Variant: funding round**
> Hi {first_name} — congrats on the round. Shipping pressure usually spikes right after, and the first thing that gets cut is honest E2E on wallet flows.
>
> When {company} last shipped a wallet-touching change, what verified it end-to-end?

**Variant: SDK release (Segment B)**
> Hi {first_name} — ran through the {sdk} v{X} quickstart after the release. Two small things in the connect flow worth a look — happy to share the traces, no strings.
*(Only send if you actually did it — the "finding first" play.)*

## T2 — Value drop (~day 6, no reply to T1)
> One more thing that might be useful regardless: I published the full failure-mode catalog for driving a real MetaMask headless in CI (Synpress 4.x pins a MetaMask that can't broadcast on Base Sepolia; popup boot takes ~30s; Blockaid stacks two warning modals…).
>
> {link to repo or relevant post}
>
> If wallet-flow coverage is on your roadmap this quarter, worth 20 minutes?

## T3 — Breakup (~day 14)
> Closing the loop, {first_name} — I'll assume the timing's wrong. If a wallet-flow regression ever eats a sprint (or a user's gas), the writeup lives here: {repo}. Good luck with {current_thing_they're_shipping}.

→ Mark `dormant` in pipeline.csv. Recycle on next signal (≥90 days).

## Engagement rules (the non-message channel)

- 15 min/week: substantive comments on target-company engineers' posts (technical, never "great post!").
- Reply same-day to anyone complaining about Synpress/wallet testing anywhere — answer completely in public, link only if asked. This is the highest-converting activity per minute.
