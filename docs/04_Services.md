# 04 — Services (Productized)

Three packages. Fixed scope, fixed price, clear deliverable. Custom work only above the day-rate floor.

> **Pricing is quoted directly, not published.** Figures live in `private/05_Pricing.md` (local only). Published rates anchor the conversation before value is established, and a published discount rate means nobody ever pays the standard one.

---

## Package 1 — Wallet-Layer Audit  *(the foot in the door)*

**Promise:** Know exactly where your wallet-driven flows break — with reproducible evidence, not opinions.

**The frame:** this sits beside the smart-contract audit you already budget for, and covers the layer that audit doesn't reach — the one that builds, signs and submits the transaction. See `02_Positioning.md` for why the word matters.

**What happens:**
1. We map every wallet-driven flow in your dApp (connect, network switch, each transaction type, failure paths).
2. We exercise all of them with a **real wallet on a real chain** — headed and headless, across MetaMask + your top supported wallets.
3. We attack the negative cases: rejected signatures, wrong network, over-sized amounts, security-scanner interference, popup races.

**Deliverables:**
- **Video evidence of every failure** — recorded, reproducible, with exact conditions. Not a PDF of opinions.
- Findings report: every defect with severity, reproduction steps, and a Playwright trace
- Risk map: which flows can cost users gas or funds today
- Test-strategy blueprint: what an honest E2E suite for your dApp looks like, effort-estimated
- **You keep the harness.** It runs in your CI after we leave.
- 30-min readout call

**Duration:** 2 weeks · **Effort:** ~30–40 hrs · **Price:** quoted directly (founding-client terms available for the first three clients, in exchange for a named case study)

### The guarantee — first three clients

> **If we don't find something that changes what you ship, you don't pay.**

Not a discount and not desperation. **There is no hit rate to quote — no engagement has been delivered yet, and that is precisely why the guarantee exists.**

What *can* be checked, by anyone, is narrower and more useful. Every prospect codebase examined so far has a **publicly visible gap in wallet-layer coverage**: a mocked EOA provider standing in for a wallet, a Safe-over-WalletConnect branch covered by fixtures only, a faked relay substituted because the real one is too flaky to test against. Those are deliberate engineering trades with stated reasons — **not defects**, and calling them defects would be wrong. The bet is that a real wallet driving the real frontend finds something on the far side of that boundary. It is a bet, and it is priced as one.

> **Correction, 2026-08-08.** An earlier version of this paragraph claimed "a hit rate that is currently 4 out of 4". That number was withdrawn: one of the findings behind it had itself been retracted before it was ever filed (`matrix/METHODOLOGY.md` §7, *"The one that got closest to a vendor's inbox"*), so the figure was wrong in the document describing what we sell. A project that publishes its own retractions cannot carry an unbacked number two files away. If a hit rate is ever quoted again it will name the engagements it counts.

It exists because the obstacle to a first sale is never the price. It is that nobody has bought before and there is no reference to point at. The guarantee removes the buyer's entire risk, and the resulting case study is worth more than the fee.

**Retire this once two named references exist.**

**Why the package exists:** small enough to buy without procurement; the blueprint sells Package 2.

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

**Duration:** 4–8 weeks (part-time delivery) · **Price:** fixed, quoted after Audit scoping. Audit fee credited if booked within 60 days.

---

## Package 3 — Wallet-Flow Retainer  *(the recurring revenue)*

**Promise:** Your suite stays green while MetaMask, your dApp, and the chain all change underneath it. Break alerts before your users notice.

**Includes (monthly):**
- Suite maintenance: wallet-version bumps, selector updates, flake triage
- Nightly runs + failure diagnosis (real defect vs. environment — with evidence)
- Up to 2 new specs/month as your product ships
- Release-gate runs on demand (pre-deploy)
- Monthly quality report

**Price:** quoted monthly; a higher band applies to a suite we didn't build (2-week onboarding audit required) · 3-month minimum

**Capacity note (solo, side project):** max 3 concurrent retainers + 1 build. That's the healthy ceiling — see `private/14_Financial_Model.md` (local only).

---

## Segment-B variant — SDK Integration Assurance (for wallet-infra companies)

Continuous verification that *their* SDK works inside real dApps: we maintain a matrix of reference integrations (React/Next/mobile web × chains × auth methods) and run it against every SDK release. Priced as a retainer at the top band. One client here = flagship.

---

## What we don't do (say it early, refer out, collect goodwill)

- Smart-contract security audits → refer to audit firms (see `10_Partnerships.md` — referral partners)
- General manual QA staffing
- Load/performance testing of nodes
- Anything on mainnet with client funds at risk — test flows run on testnets or controlled wallets only
