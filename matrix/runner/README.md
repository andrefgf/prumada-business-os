# Runner — it already exists. It's `defi-wallet-e2e`.

Reassessed 2026-07-21 after reading the actual `defi-wallet-e2e` source. The earlier "standalone runner" sketch was wrong: rebuilding the wallet-driving layer from scratch would duplicate the single hardest, most battle-tested part of the whole project. **The runner is a thin extension of `defi-wallet-e2e`, not a new codebase.**

## What defi-wallet-e2e already gives us

| Need | Already there |
|---|---|
| Real MetaMask, cached profile, **headless-safe** unlock | `fixtures/metamask.ts` + `utils/wallet-cache.ts` |
| Approve / reject a wallet popup, with all the headless + Blockaid + multi-step handling | `utils/metamask-actions.ts` |
| Ground truth from the node (balances, not DOM) | `utils/onchain.ts` |
| Connect / reject / on-chain transaction as behaviour | `utils/helpers.ts` |
| Aave (Base Sepolia) selectors | `utils/selectors.ts` |

Three of the four matrix flows are near-direct reuses:

- **connect** → `connectWallet()` + read `eth_accounts` for ground truth
- **reject** → `rejectConnection()` (the existing spec already does exactly this)
- **transaction (ground truth)** → `supply()` + `onchain.tokenBalance()` before/after

The only genuinely new flow is **reconnect** (reload, assert same wallet + account, no modal — the Safe #8307 class), and it's a few lines against the existing fixture.

## The real cost curve — read before promising coverage

The 80-cell grid is **not** 80 equal units of work:

- **Each wallet ≈ one `metamask-actions.ts`.** MetaMask is done. Rabby, OneKey, Phantom each have their own extension popup UI, their own testids, their own quirks. That's the expensive axis.
- **Each dApp ≈ one `selectors.ts`.** Aave is done. Cheaper than a wallet, but still real per-dApp work.
- **`sign` (personal_sign + recovery) is net-new** for every wallet. Defer it, or add it once one signing dApp is wired.

## Honest v1 — publishable, mostly built already

**MetaMask × Aave, all four flows.** ~1 new spec, reusing everything above.

Then widen along the **cheap axis first**: more dApps under MetaMask (each a `selectors.ts`), because a dApp adapter is far less work than a wallet driver, and MetaMask-only-across-many-dApps is *already novel* — nobody publishes even that with ground-truth assertions.

Wallets (Rabby → OneKey → Phantom) come after, each a real project, each expanding the grid a column at a time.

**v1 milestone: MetaMask × {Aave, +2 more dApps} × 4 flows ≈ 12 real cells, published.** Not 80. Twelve true cells beats eighty guessed ones, and it's the same argument as `flows.md`: a green count you can't stand behind is worth nothing.

## Where it lives

Runner code goes in **`defi-wallet-e2e`** (ideally a branch), reusing its fixture and utils. It emits results in the matrix CSV schema; you copy that into `prumada-business-os/matrix/data/results.csv` and `node build.mjs` renders it. Two repos, one copy step — revisit if it gets annoying, but don't duplicate the wallet machinery to avoid it.

## Next session, against real filenames

1. Branch `defi-wallet-e2e`: `git checkout -b matrix-runner`.
2. Add `tests/matrix/aave.metamask.spec.ts` — connect / reject / reconnect, reusing `helpers.ts`. (First draft written 2026-07-21, untested — run it headed first.)
3. Each test logs a `MATRIX: <dapp>/<wallet>/<flow> = <result>` line; transcribe with `record.mjs`, then `build.mjs`.
4. Add the transaction-ground-truth cell (`supply` + `onchain`) once the first three are green.
5. Only then: second dApp (`selectors.ts` #2). Wallets come later.
