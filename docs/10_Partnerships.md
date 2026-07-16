# 10 — Partnerships

## Priority 1 — Smart-contract audit firms (the natural referral pair)

**Logic:** Every audited protocol has an unaudited frontend. Audit firms constantly get asked "do you also test the app?" and say no. We are their answer; they are ours ("can you audit our contracts?" → referral out).

**Targets:** boutique and mid-size audit firms (Trail of Bits–tier will be hard to reach; start with 5–20 person firms), especially EU-based ones.

**Pitch to them:** "Your clients' incidents increasingly start in the frontend, not the contracts. Refer the app layer to a specialist; we refer all audit requests to you. No fees needed initially — symmetric referral."

**Motion:** identify 15 firms → warm intro or signal-based outreach → offer a joint blog post ("contract audit ≠ app assurance") as the low-friction first collaboration.

## Priority 2 — Ecosystem foundations & grant programs

**Logic:** L2s compete on developer experience and ecosystem quality. Open-source wallet-testing tooling for their stack is exactly what grant programs fund — and the defi-wallet-e2e repo already targets Base Sepolia.

**Targets & plays:**
- **Base (Coinbase)** — repo already runs on Base Sepolia; natural first application. Builder grants / retroactive funding.
- **Optimism** — RetroPGF: open-source tooling with demonstrated ecosystem usage is the ideal profile. Ship tool → document usage → apply.
- **Arbitrum / Polygon / Scroll / Linea ecosystems** — porting the suite patterns per-chain is a fundable, repeatable grant story.

**Grant asset ideas (each doubles as marketing):**
1. Open-source wallet-flow test starter kit for [chain] dApps
2. Public "wallet-flow health" dashboard for a chain's top-20 dApps (nightly real-wallet runs) — this is also the SaaS prototype
3. CI templates + docs: "add real-wallet E2E to your dApp in a day"

## Priority 3 — Wallet-infra vendors (partner AND customer)

Privy/Dynamic/Web3Auth/Magic/Para/Openfort-class companies: partner motion is "we're the recommended integration-testing partner for your customers", customer motion is `04_Services.md` § SDK Integration Assurance. Start as customer-outreach; partnership follows delivery.

## Priority 4 — Dev shops building dApps

Web3 development agencies ship dApps but rarely carry wallet-E2E capability. White-label arrangement: they sell "testing included", we deliver. 2–3 steady agency relationships ≈ one retainer of baseline income. Find them where they sell (Clutch listings, ecosystem partner pages).

## Priority 5 — Local: Lisbon/Portugal Web3 scene

Lisbon is one of Europe's densest crypto hubs. Web3 Lisbon meetups, ETHLisbon, NearCon-type events: give the "everything that broke testing MetaMask" talk — it's a crowd-pleaser and the room contains buyers. Also: Portuguese dev shops serving international crypto clients (Priority 4 overlap).

## Rules

- Partnerships are month-3+ work, **except** grant applications (start month 1 — lead times are long and the repo is ready).
- Every partnership must have a concrete first artifact (joint post, referral, grant application) within 30 days or it's a coffee chat, not a partnership.
- Track in `crm/pipeline.csv` with `type=partnership`.
