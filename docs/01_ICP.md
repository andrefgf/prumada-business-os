# 01 — Ideal Customer Profile

## The one-liner

Teams shipping **wallet-driven user flows** (connect → sign → transact → settle) who cannot afford those flows to break, and whose engineers hate maintaining wallet E2E tests as much as everyone else does.

## Why this ICP exists

Wallet-driven flows are the hardest, least-automated part of dApp testing. MetaMask popups, network switching, security scanners, headless quirks, and irreversible on-chain state are exactly where internal QA gives up and starts mocking. A mocked wallet test proves nothing a user cares about. Prumada exists because the honest version of this work is painful, niche, and rarely worth an internal hire — but always worth an expert.

## Segments (priority order)

### Segment A — DeFi protocol frontends (primary)
- **Who:** Teams running a web frontend on top of a live protocol: lending, DEX, staking, yield, perps.
- **Examples of the type:** Aave-like lending UIs, Uniswap-like swap UIs, liquid staking dashboards, perps frontends.
- **Size:** 5–50 engineers, Series Seed–B, or established DAOs with funded frontend teams.
- **Pain:** A frontend bug that submits a bad transaction costs users gas or funds → public incident → TVL flight. Their smart contracts are audited; their *frontend* is not tested against a real wallet.
- **Trigger events:** new market/chain deployment, UI redesign, wallet-integration migration, post-incident.

### Segment B — Wallet SDK / embedded-wallet infrastructure (highest leverage)
- **Who:** Companies selling wallet SDKs, embedded wallets, account abstraction, onboarding infra (the Privy / Dynamic / Web3Auth / Magic / Para / Openfort / thirdweb category).
- **Pain:** Their product IS the wallet flow. Every client integration is a surface that can break. They need continuous E2E across browsers, dApp types, and chains — and their customers churn when integrations break silently.
- **Why highest leverage:** one client here = recurring work + they refer their own customers to us.
- **Trigger events:** SDK major-version release, new chain support, new auth method, big enterprise client signed.

### Segment C — Wallets themselves (browser-extension and mobile)
- **Who:** Teams shipping wallet extensions/apps (MetaMask-alternatives, chain-specific wallets, exchange wallets).
- **Pain:** Regressions in connect/sign flows against the top-100 dApps; every release risks breaking half the ecosystem.
- **Note:** Longer sales cycles; often have internal QA. Enter via content and open-source credibility, not cold outreach.

### Segment D — L2s / ecosystem foundations (grants channel)
- **Who:** Chain foundations (Base/Optimism/Arbitrum-type ecosystems) with grant programs and an interest in ecosystem app quality.
- **Play:** Grants to build open-source testing tooling for their ecosystem; paid audits for their flagship apps. This funds the open-source flywheel.

## Buyer personas

| Persona | Title | Cares about | Objection to expect |
|---|---|---|---|
| **The Owner** | Head of Engineering / CTO (5–50 eng) | Not being the next frontend-drains-funds headline; eng time going to features not test maintenance | "We have QA" / "Our devs write tests" |
| **The Champion** | Senior frontend / dApp lead | The Synpress pain is real to them personally; they've lost weeks to it | "We almost have it working" |
| **The Blocker** | Existing QA lead | Territory | Position as specialist augmentation, never replacement |

**Decision dynamics:** In Seed–B companies the Owner decides alone in days. The Champion finds us through content/GitHub. Sell to the Champion's pain, close on the Owner's risk.

## Qualification checklist (all must be true)

- [ ] Live product with real users signing transactions (not a whitepaper-stage project)
- [ ] Funded (raised in the last 24 months) OR revenue-generating OR foundation-backed
- [ ] Wallet flow is core to their product, not incidental
- [ ] Engineering team ships frequently (active GitHub / changelog / releases)
- [ ] English-speaking buying process

## Disqualifiers

- Anonymous teams with no legal entity (payment + reputation risk)
- Pre-product projects ("we'll need testing later" — they won't pay now)
- Pure smart-contract shops wanting audits (that's a security-audit firm's job — refer out, collect goodwill)
- Gambling/high-regulatory-risk verticals (reputation)

## Budget reality

- Segment A/B companies pay **$150–250/hr equivalent** for specialist contractors without blinking; a $10–30k fixed-scope project is a routine engineering purchase below board-approval thresholds.
- The comparison point is not "QA salary" but **incident cost**: one frontend bug that costs users funds is a 6–7 figure event plus TVL flight.
