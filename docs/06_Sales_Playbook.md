# 06 — Sales Playbook

## Pipeline stages (mirror these in `crm/pipeline.csv`)

| Stage | Definition | Exit criteria |
|---|---|---|
| 1. Signal | Buying signal detected, not yet contacted | First touch sent |
| 2. Contacted | Touch sent, awaiting reply | Reply received (or 3 touches → dormant) |
| 3. Conversation | Replied; qualifying | Discovery call booked |
| 4. Discovery | Call done, pain confirmed | Proposal sent |
| 5. Proposal | Proposal in their hands | Verbal yes / no |
| 6. Won | Signed + paid | Kickoff |
| — Dormant | Went quiet | Recycle at 90 days with a new signal |
| — Lost | Explicit no | Log reason; ask for referral anyway |

**Velocity rule:** every open item advances or gets a dated next step every Friday. No zombie deals.

## Discovery call script (30 min)

**Prep (10 min before):** their GitHub org, latest releases, wallet integrations, the signal that got them here, one specific defect-risk hypothesis.

1. **Open (2')** — "I read your [specific PR/release]. Before I pitch anything: what does your wallet-flow testing look like today?"
2. **Pain excavation (10')** —
   - "Walk me through what happens when MetaMask ships a breaking UI change."
   - "What's mocked in your current suite?" *(the money question)*
   - "Has a frontend bug ever reached users? What did it cost?"
   - "Who fixes wallet-test flake today, and what does that do to their sprint?"
3. **Credibility drop (5')** — one story, not a pitch: the Synpress 13.13.1 broadcast bug and the viem control experiment. Engineers lean in here.
4. **Fit check (5')** — flows in scope, wallets supported, chains, CI setup, timeline, "who besides you cares about this?"
5. **Close (5')** — one of:
   - Clear fit → "The right first step is the two-week Wallet-Layer Audit. Fixed price, report + blueprint, and you keep the harness. I can start [date]." (Quote the figure verbally — see `private/05_Pricing.md`.)
   - Unclear → "I'll send a one-pager and a 3-bullet risk hypothesis for your stack by Friday."
   - No fit → say so, refer out, ask who else is fighting wallet tests.

**Never:** free work beyond the risk hypothesis, "pilot for exposure", discounts on the call (sleep on it).

## Qualification (BANT, honest version)

- **Budget:** funded ≤24mo or revenue? If they flinch at the Audit fee, disqualify.
- **Authority:** talking to Owner or Champion? Champion → "who signs?" and get them on call 2.
- **Need:** real users signing transactions + something recently changed (the signal).
- **Timing:** shipping something wallet-touching this quarter? If not → nurture list.

## Objection handling

| Objection | Response |
|---|---|
| "We have QA" | "Internal QA on wallet flows usually means mocked flows — check your suite for `window.ethereum` stubs. We're the layer they gave up on. Augmentation, not replacement." |
| "Devs write our tests" | "Same answer + your devs will thank you. Wallet E2E is a maintenance tax; the repo documents ~6 failure modes that each eat a week." |
| "We use Synpress already" | "Passing headed or headless? In CI? Against current MetaMask? [pause] That's the gap." |
| "No budget now" | "When's the next release that touches wallet flows? I'll check in 3 weeks before it." → nurture with signal monitoring |
| "Send a proposal" (call 1, no discovery) | "Happy to — 15 minutes of questions first so I don't quote fiction." |
| "Can you also audit contracts?" | "No — and you don't want a generalist there. I'll intro you to [audit partner]. We cover the layer that builds the transactions." |

## Proposal rules

- 48h turnaround max. Use `outreach/proposals/proposal_template.md`.
- One page + appendix. Price on page 1. Three options is a trap for a solo — offer **one** recommended package + optional retainer.
- Expiry date on every proposal (14 days) — real, because capacity is real.
- Follow up day 3, day 8, day 13. Then dormant.

## After the win

1. Kickoff within 7 days. 2. Weekly written update, every week, no exceptions (this is the retention engine). 3. At delivery: ask for testimonial + referral in the same call. 4. Log everything reusable into `content/` ideas.
