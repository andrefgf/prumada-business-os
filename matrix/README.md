# Wallet Compatibility Matrix

Public record of which wallets work with which dApps, for which flows — tested with **real wallets, no mocks**. Every failing cell carries video evidence. Every vendor gets right of reply before anything is published.

Spec and rationale: [`../docs/15_Wallet_Compatibility_Matrix.md`](../docs/15_Wallet_Compatibility_Matrix.md).

## What's here tonight

The **data + presentation layer** — the half that needs no wallet automation.

- `data/results.csv` — 80 cells (5 dApps × 4 wallets × 4 flows), all `pending`. This is the schema and the plan.
- `data/wallets.csv` — the wallet-identity reference. **Real data**, collected 2026-07-21 on a four-extension browser.
- `build.mjs` — pure Node, no dependencies. Reads the CSVs, writes a static `index.html`.
- `index.html` — the rendered matrix. Open it in a browser; it needs nothing.

## What's NOT here yet

The **runner** — the part that drives real MetaMask / Rabby / OneKey / Phantom through each flow and writes results back into `results.csv`. That's the next session, and it needs `defi-wallet-e2e` open to lift the wallet-driving layer out of it.

Until then, cells can be filled by hand as you test, and `build.mjs` re-renders.

## Rebuild

```bash
cd matrix
node build.mjs
```

## The rule that protects this

**Right of reply, always, before publication.** A cell goes public only after the vendor has had 10 working days to respond, fix, or dispute — and their response is published alongside. That is the line between a respected resource and a hit list, and the line is the whole value.

Nothing in here is published until that process has run. The header says "not yet published" for a reason.
