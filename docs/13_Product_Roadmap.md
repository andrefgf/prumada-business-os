# 13 — Product Roadmap

Services → open-source tools → product. Each stage funds and markets the next.

## Now (months 0–3): Services + the proof asset

- **defi-wallet-e2e** stays the flagship: keep it green, ship the roadmap items in its README (Foundry fork suite, liquidation scenario).
- ✅ **MetaMask bug report filed upstream** (2026-07-17): https://github.com/MetaMask/metamask-extension/issues/44598 — link it in outreach and Post 3.
- Deliver Audits and first Build. Extract every reusable piece into internal libraries as we go.

## Next (months 3–9): Open-source tooling (inbound engines)

Ordered by leverage:

1. **wallet-e2e-toolkit** *(extracted from client work + defi-wallet-e2e)* — the maintained, working alternative to Synpress's broken parts: wallet cache builder, headless-safe MetaMask fixture, notification-page handling, scanner-modal handling, on-chain assertion helpers. This is the single highest-leverage artifact: every install is a lead, every GitHub issue is a conversation.
2. **dapp-flow-monitor** — nightly real-wallet runs against a dApp's critical flows + alerting. Built once for retainer delivery (it IS the retainer's engine), published as self-hostable OSS with a hosted tier later.
3. **The business-os automation stack** (`automation/` here) — publishing the lead-scoring/GitHub-monitor tooling as build-in-public content; not a product, but a content magnet for the dev audience.

## Later (months 9–18): The SaaS wedge

**Hosted wallet-flow monitoring** — "Datadog synthetics for wallet flows":
- Client defines critical flows (or we onboard them via a Build).
- We run them nightly/on-release against real wallet extensions on real chains (testnet + mainnet-fork).
- Dashboard + Slack/PagerDuty alerts with Playwright traces attached.
- Pricing hypothesis: a self-serve tier well below the retainer, with a higher SLA tier — undercuts our own retainer for standardized cases, scales past solo capacity. Figures in `private/05_Pricing.md`.

**Validation gates before writing SaaS code:**
- [ ] ≥ 3 retainer clients effectively paying for the manual version
- [ ] dapp-flow-monitor OSS has external users running it themselves
- [ ] ≥ 5 discovery calls where "can we just get the alerts without the consulting?" came up unprompted

## Moats being built (in order of durability)

1. **The failure-mode catalog** — documented, tested knowledge of how wallet automation breaks. Compounds with every client.
2. **The reference-integration matrix** (from Segment B work) — wallets × frameworks × chains, continuously verified.
3. **Distribution** — the OSS install base + the SEO fortress articles.
4. **The database** — 500+ scored companies with signal history.

## Explicit non-goals

- No generalist QA platform. No mobile-app testing (different craft) until a client pays for the learning curve. No building a Synpress fork to maintain for free — extract *our* toolkit, don't adopt their debt. No paid ads.

## Decision log

| Date | Decision | Why |
|---|---|---|
| 2026-07 | Business OS repo public, pipeline data private | Build-in-public flywheel; competitors reading strategy docs is fine — execution is the moat |
| 2026-07 | EUR pricing, fixed-scope packages | Solo capacity needs scope control; EU base |
| | *(append as decided)* | |
