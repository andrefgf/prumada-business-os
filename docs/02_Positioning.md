# 02 — Positioning

## Positioning statement

**For** Web3 teams whose users sign real transactions, **Prumada** is the QA specialist that tests wallet-driven flows **against real wallets and real chains — no mocks** — so that a UI bug never costs a user funds. **Unlike** generalist QA agencies with a "blockchain page", we do only this, we've published the hardest parts open-source, and you can read our test suites before you hire us.

## The category we occupy

Not "QA services". Not "blockchain testing". The category is:

> **Wallet-flow assurance** — proving that connect, sign, transact, and settle actually work for real users, with assertions read back from the chain.

Owning a micro-category beats competing in a big one. Every competitor says "Web3 QA". Nobody says "we test the wallet popup layer, which is where your suite gave up and started mocking."

## The enemy (what we position against)

1. **Mocked wallet tests.** A test that stubs `window.ethereum` proves the frontend renders — not that a user can transact. This is the industry default and it is theater.
2. **DOM-only assertions.** A row appearing in the UI is not settlement. We read balances from the node.
3. **"We have Synpress set up."** Synpress 4.x pins a MetaMask that can't broadcast on modern testnets; most teams discover this after weeks. We've already replaced its runtime and documented every failure mode.

## Proof points (in order of strength)

1. **[defi-wallet-e2e](https://github.com/andrefgf/defi-wallet-e2e)** — public suite driving a real MetaMask through the full Aave v3 lending lifecycle, every transaction really signed and settled, green in CI. The README documents the broken-toolchain workarounds no one else has published.
2. **The control experiment** — isolated a MetaMask RPC-mangling bug from dApp/chain/RPC by replaying the identical transaction through viem. This is the level of diagnosis clients are buying.
3. **The negative-case philosophy** — "an over-sized supply must be blocked *before it reaches the wallet*; a UI that lets the chain revert has already cost the user gas." This sentence closes deals with engineers.

## Messaging by audience

| Audience | Lead message |
|---|---|
| CTO / Head of Eng | "Your contracts are audited. Your frontend — the thing that builds the transactions — is not. That's where users actually lose money." |
| Frontend lead (Champion) | "We test with a real MetaMask in CI. Yes, headless. Yes, it's as painful as you think — we've published how." |
| Wallet-infra companies | "Every SDK release, we run your quickstarts against real dApps on real chains and tell you what broke before your customers do." |
| Ecosystem foundations | "Open-source wallet-testing tooling for your ecosystem, plus audits for your flagship apps." |

## Competitive map

| Competitor type | Examples | Their weakness | Our line |
|---|---|---|---|
| Generalist QA agency w/ web3 page | BugRaptors, QACraft, Kualitatem, Alphabin | Body-shop model; no published wallet-layer work | "Ask them to show you a passing CI run with a real wallet." |
| Web3-specialist agency | Test3 Labs | Broad (API/contracts/UI); staff-aug model | We are narrower and deeper: the wallet layer only |
| Premium E2E platform | QA Wolf (web3 vertical) | Expensive, US-centric, platform lock-in | Senior specialist, no platform, you own the suite |
| Internal QA | — | Wallet layer defeats generalists (documented) | Augmentation, not replacement |

## Brand

- **Name story:** *Prumada* — Portuguese for plumb line. The instrument that proves a structure is true. Verification, not decoration.
- **Voice:** engineer-to-engineer, specific, honest about costs and limitations (the repo's "~20 minutes because we don't mock — that's the honest cost" tone). No growth-hacker language.
- **Visual cue:** plumb line / vertical
- **Tagline candidates:**
  - *Prumada — wallet flows, verified on-chain.*
  - *We test what your users actually do: sign.*
  - *No mocks. Real wallets, real chains, real assertions.*
