# 07 — Outbound System

Full templates live in `outreach/`. This doc is the system.

## The core rule

**Every touch references a concrete, dated, technical signal.** Not "I help Web3 companies with QA" — but "saw you merged wagmi v2 migration last Tuesday; that migration breaks connect-flow tests in two specific ways."

The automation stack (`automation/`) exists to surface these signals at scale. A solo founder sending 15 signal-based touches/week beats an SDR sending 500 sprays.

## Signals worth acting on (from `11_Lead_Scoring.md`)

| Signal | Where detected | Window | Angle |
|---|---|---|---|
| Wallet-related PR merged (wagmi/viem/walletconnect/metamask deps) | github-monitor | 2 weeks | "That change breaks X — has your suite caught it?" |
| New chain/market deployment | changelog, X, blog | 4 weeks | "New chain = new network-switch flows = the least-tested path" |
| Funding round | funding-monitor | 8 weeks | "Congrats — shipping pressure is about to spike; here's the layer that breaks first" |
| Frontend/QA job posting | careers pages | while open | "Before you hire full-time for this, here's the specialist math" |
| Public incident/postmortem (frontend-related) | X, forums | 1 week — tactful | Helpful analysis, zero pitch, in public |
| Wallet SDK major release (Segment B) | github-monitor | 2 weeks | "Ran your quickstart against real dApps — 2 findings, want them?" |
| Synpress/wallet-testing complaint on X/GitHub issues | manual + search alerts | same day | Answer the question fully in public. This converts. |

## Sequences (templates in `outreach/`)

### LinkedIn (primary — buyers live here)
1. **T0:** Connection request, no note (higher accept rate) OR 200-char note if signal is very strong.
2. **T+2d (accepted):** Signal message — their PR/release, one insight, one question. No pitch, no link.
3. **T+6d:** Value drop — trace, finding, or the relevant blog post. Soft CTA: "worth 20 minutes?"
4. **T+14d:** Breakup — "closing the loop; if wallet-flow testing bites later, the writeup lives here."

### Email (when LI fails or no presence)
1. **T0:** Signal email — subject = their repo/release, 90 words, one question.
2. **T+4d:** Reply-bump with one new fact ("also noticed your Playwright config runs headed-only in CI…").
3. **T+10d:** Breakup + link to the public suite.

### The "finding first" play (highest conversion, use on top-10 targets only)
Spend 60–90 min actually testing their public dApp's wallet flow. Find one real issue (there is always one — popup race, scanner modal, network-switch dead end). Send the reproduction video/trace. This is the audit selling itself. Budget: 2/week max.

## Volume model (10 hrs/wk constraint)

| Metric | Weekly target |
|---|---|
| New companies scored | 20 (automated) |
| New sequences started | 10 |
| Total touches (incl. follow-ups) | 15–25 |
| Expected replies | 3–5 |
| Expected calls | 1–2 |
| Expected wins | 0.3–0.5 (1 audit / 2–3 weeks once tuned) |

## Hygiene

- LinkedIn: stay under ~15 connection requests/day; personalize; never automate the sending itself (account risk).
- Email: individual sends (no bulk tools until volume justifies), plain text, real signature, one link max, honor opt-outs immediately, GDPR-clean (B2B legitimate interest, business addresses, easy opt-out).
- Log every touch in `crm/pipeline.csv` the moment it's sent — the Friday review depends on it.
