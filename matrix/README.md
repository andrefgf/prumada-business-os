# Wallet Compatibility Matrix

Public record of which wallets work with which dApps, for which flows — tested with **real wallets, no mocks**. Every verdict is read from the chain, the wallet, or a recovered signature, never from the dApp's UI. Every vendor gets right of reply before anything is published as a finding.

- **How a cell is measured, and what it claims:** [`METHODOLOGY.md`](./METHODOLOGY.md)
- **What each flow asserts:** [`flows.md`](./flows.md)
- **Right of reply, timelines, disclosure log:** [`DISCLOSURE.md`](./DISCLOSURE.md)
- **Why this exists at all:** [`../docs/15_Wallet_Compatibility_Matrix.md`](../docs/15_Wallet_Compatibility_Matrix.md)

## Current scope

**16 cells** — Aave on Base Sepolia × {MetaMask, Rabby, OneKey, Phantom} × {connect, sign, reconnect, reject}.

Deliberately narrow. An earlier plan had 80 cells across five dApps; it was cut, because 80 pending cells is a promise and 16 recorded ones are a result. The scope widens once a column is complete, not before.

**7 measured · 1 blocked · 8 pending.**

*This used to read "Recorded: 8 of 16", which counted the blocked cell as a result.
By this matrix's own definition `blocked` means **we could not measure it** — the
opposite of a result — and a document this insistent about the difference should
not blur it in its own summary line. Corrected 2026-08-08.*

| wallet | connect | sign | reconnect | reject |
|---|---|---|---|---|
| MetaMask | pass ⚑ | pass | pass | pass |
| Rabby | blocked | pass | pass | pass |
| OneKey | pending | pending | pending | pending |
| Phantom | pending | pending | pending | pending |

Every recorded cell links to the CI run that produced it.

**The `connect` row is currently under correction, and the story is worth reading before you trust anything else here.** The Rabby cell read `fail` for one day. It was withdrawn — before any vendor was contacted — once a narrowing experiment showed the wallet had behaved correctly throughout and the verdict came from an asymmetry in our own test harness: one column declined the dApp's mid-connect chain-switch request, the other blind-approved it, and the resulting difference was written down as a difference between the wallets.

The MetaMask cell carries ⚑ for the same reason. It has not been shown wrong, so it is not retracted; it has not been shown right either, so it is not trusted. Asymmetry contaminates both columns — only one of them looked broken.

Full account: [`METHODOLOGY.md` §7](./METHODOLOGY.md#7-harness-bugs-are-published-too). Status of the live, wallet-independent finding that came out of it: [`DISCLOSURE.md`](./DISCLOSURE.md).

## What's here

- `data/results.csv` — the cells. One row per dApp × wallet × chain × flow.
- `data/wallets.csv` — wallet-identity reference. Real data: the same machine reporting different `window.ethereum` flags on different dates after a single extension install.
- `build.mjs` — pure Node, zero dependencies. Reads the CSVs, writes a static `index.html`. Failing cells render as links to their evidence.
- `index.html` — the rendered matrix. Open it in a browser; it needs nothing.

The runner that drives the wallets lives in a separate repository: [`defi-wallet-e2e`](https://github.com/andrefgf/defi-wallet-e2e). Results land here as CSV rows with a run link.

## Rebuild

```bash
cd matrix
node build.mjs
```

## The rule that protects this

**Right of reply, always, before publication.** A cell goes public as a finding only after every affected party — dApp *and* wallet, not just the one you suspect — has had 10 working days to respond, and their response is published alongside it, unedited.

That is the line between a resource people cite and a hit list people sue. The line is the whole value.
