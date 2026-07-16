# 04 — Services (Productized)

Three packages. Fixed scope, fixed price, clear deliverable. Custom work only above the day-rate floor (see `private/05_Pricing.md`, local only).

---

## Package 1 — Wallet Flow Audit  *(the foot in the door)*

**Promise:** In two weeks, know exactly where your wallet-driven flows break — with reproducible evidence, not opinions.

**What happens:**
1. We map every wallet-driven flow in your dApp (connect, network switch, each transaction type, failure paths).
2. We exercise all of them with a **real wallet on a real chain** — headed and headless, across MetaMask + your top supported wallets.
3. We attack the negative cases: rejected signatures, wrong network, over-sized amounts, security-scanner interference, popup races.

**Deliverables:**
- Findings report: every defect with severity, reproduction steps, and a Playwright trace
- Risk map: which flows can cost users gas or funds today
- Test-strategy blueprint: what an honest E2E suite for your dApp looks like, effort-estimated
- 30-min readout call

**Duration:** 2 weeks · **Effort:** ~30–40 hrs · **Price:** [redacted] fixed (founding-client rate [redacted] max 3 clients, named case study required)

**Why it exists:** small enough to buy without procurement; the blueprint sells Package 2.

---

## Package 2 — E2E Suite Build  *(the core offer)*

**Promise:** A CI-green Playwright suite that drives a real wallet through your critical flows and asserts settlement on-chain. You own all the code.

**Scope (standard):**
- Up to 12 critical-flow specs (connection lifecycle, core transaction flows, key negative cases)
- Real wallet extension in CI (headless), with the boot/popup/scanner handling already solved
- On-chain assertion utilities (balances, positions read from the node)
- Selector/action architecture: one file to fix per UI redesign (the defi-wallet-e2e design rule)
- CI pipeline (GitHub Actions), trace + screenshot reporting, preflight balance checks
- Handover: docs + 2 pairing sessions with your team

**Duration:** 4–8 weeks (part-time delivery) · **Price:** [redacted] fixed after Audit scoping. Audit fee credited if booked within 60 days.

---

## Package 3 — Wallet-Flow Retainer  *(the recurring revenue)*

**Promise:** Your suite stays green while MetaMask, your dApp, and the chain all change underneath it. Break alerts before your users notice.

**Includes (monthly):**
- Suite maintenance: wallet-version bumps, selector updates, flake triage
- Nightly runs + failure diagnosis (real defect vs. environment — with evidence)
- Up to 2 new specs/month as your product ships
- Release-gate runs on demand (pre-deploy)
- Monthly quality report

**Price:** [redacted]/mo (suite we built) · [redacted]/mo (suite we didn't build — 2-week onboarding audit required) · 3-month minimum

**Capacity note (solo, side project):** max 3 concurrent retainers + 1 build. That's the healthy ceiling — see `private/14_Financial_Model.md` (local only).

---

## Segment-B variant — SDK Integration Assurance (for wallet-infra companies)

Continuous verification that *their* SDK works inside real dApps: we maintain a matrix of reference integrations (React/Next/mobile web × chains × auth methods) and run it against every SDK release. Priced as retainer [redacted]. One client here = flagship.

---

## What we don't do (say it early, refer out, collect goodwill)

- Smart-contract security audits → refer to audit firms (see `10_Partnerships.md` — referral partners)
- General manual QA staffing
- Load/performance testing of nodes
- Anything on mainnet with client funds at risk — test flows run on testnets or controlled wallets only
