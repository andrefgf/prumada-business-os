# 08 — Content Strategy

Starter content lives in `content/`. This doc is the system.

## Why content works unusually well for this niche

The defi-wallet-e2e README already proves the voice: specific, honest about costs, technically deep. Nobody else is publishing the wallet-testing failure modes. Every engineer who googles "synpress headless not working" at 2am is a warm lead, and there is currently no one home.

## Pillars

1. **War stories (50%)** — real failure modes and fixes. "MetaMask takes 30s to boot headless and reloading restarts the clock." Pure Champion-bait.
2. **Philosophy (25%)** — why mocked wallet tests are theater; DOM vs on-chain assertions; the negative case that saves users gas. Owner-bait: risk framing.
3. **Build in public (15%)** — Prumada's own journey: tooling, lead-scoring engine, lessons. Attracts both peers and buyers.
4. **Ecosystem commentary (10%)** — new MetaMask releases, Playwright changes, wallet-SDK launches, viewed through "what does this break?"

## Cadence (sustainable at 10 hrs/wk total sales+marketing)

- **LinkedIn:** 1 post/week (Friday). 60–90 min including engagement.
- **Blog (own site or dev.to + canonical):** 1 article / 2 weeks, weekend block. Every article answers one search query completely.
- **X:** repost LinkedIn content threaded; reply to wallet-testing pain tweets same-day.
- **YouTube (later, month 4+):** screen recordings of real suite runs — a MetaMask driving itself through a lending flow is genuinely hypnotic demo material. Traces → filmstrips → shorts.

## Distribution multipliers

- Cross-post every blog to dev.to and Hashnode with canonical links.
- Answer matching questions on Stack Overflow / GitHub issues / Synpress discussions with a full answer + link.
- One "Show HN" and one r/ethdev post per major open-source release.
- Every client deliverable spawns an anonymized war story (with permission).

## The first 10 LinkedIn posts (drafts/skeletons in `content/linkedin/`)

1. "Every transaction in this test suite is really signed and really settles on-chain. Here's why we don't mock." (launch post)
2. The Synpress 4.1.2 autopsy: the standard tool pins a MetaMask that can't broadcast on Base Sepolia.
3. The control experiment: same tx, same RPC — works via viem, fails via MetaMask. How to isolate a wallet bug.
4. "Your contracts are audited. Your frontend isn't." The layer where users actually lose money.
5. MetaMask headless is a different animal: no popup window, `load` never fires, 30s boot. Three fixes.
6. The negative case that matters: an over-sized supply must be blocked *before it reaches the wallet*.
7. Blockaid flags legitimate testnet contracts as malicious — and your automation must handle two stacked warning modals.
8. "You cannot fully repay a loan with only what you borrowed" — what interest accrual teaches about writing assertions.
9. Why our lending suite takes 20 minutes and we're proud of it (the honest cost of not mocking).
10. Build-in-public #1: I'm building a lead-scoring engine instead of buying a sales tool. Here's the architecture.

## The first 5 blog articles (outlines in `content/blog/`)

1. **"E2E testing MetaMask with Playwright in 2026: the complete failure-mode catalog"** — the SEO fortress article. Target: every "synpress broken / metamask e2e" query.
2. "Reading the chain, not the DOM: on-chain assertions for dApp tests with viem"
3. "How to test a dApp's wallet connection flow properly (connect, reject, disconnect, switch)"
4. "The two-transaction trap: why ERC-20 approve+action flows break naive test suites"
5. "Anatomy of a frontend incident: how UI bugs cost users real funds" (case-study style, public incidents)

## Rules

- Never publish client-identifiable material without written permission.
- Every post: one idea, one concrete artifact (code, trace, number), one soft pointer to the repo or an offer. No "agree?" engagement bait.
- Content debt is fine; cadence debt is not. A skipped week breaks the compounding.
