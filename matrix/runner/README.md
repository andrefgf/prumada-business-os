# Runner — architecture and the seam to defi-wallet-e2e

This locks the design so the next session is porting, not deciding. **No wallet-driving code is written here yet** — that's the part that needs `defi-wallet-e2e` open, and faking it would be the exact sin this whole project exists to expose.

## The shape

```
run loop  ──for each (dapp × wallet × flow)──►  Flow(page, wallet, dapp)
                                                     │
                        ┌────────────────────────────┼───────────────────────┐
                        ▼                             ▼                        ▼
                  DappAdapter                     Wallet                   assertion
              (per-dApp selectors)         (drives real extension)     (ground truth:
                                                                        recovered sig,
                                                                        rdns identity)
                                                     │
                                            result ──┴──►  ../record.mjs  ──►  results.csv  ──►  build.mjs
```

Three interfaces in `types.ts`:

- **`Wallet`** — drives one real extension. `approve()`, `reject()`, `selectedAccount()`, and its `rdns`. **This is the seam:** its method bodies are defi-wallet-e2e's `metamask-actions.ts`, generalised. MetaMask is the reference; Rabby / OneKey / Phantom are the same shape with different selectors.
- **`DappAdapter`** — per-dApp selectors. `openConnectAndPick`, `connectedAddress`, `triggerSign`, `lastSignature`. Aave first, because defi-wallet-e2e already drives it.
- **`Flow`** — the four verdicts, one per `flows.md` spec.

## The flows, as assertions (not DOM checks)

```ts
// sign — the thesis in code. The signature is recovered and checked; nothing
// is taken on trust from the dApp's UI.
const sign: Flow = async (page, wallet, dapp) => {
  const { message } = await dapp.triggerSign(page)
  await wallet.approve()
  const sig = await dapp.lastSignature(page)
  if (!sig) return { result: 'fail', notes: 'no signature surfaced' } // evidence added by runner
  const signer = recoverMessageAddress({ message, signature: sig })   // ground truth
  const account = await wallet.selectedAccount()
  return signer.toLowerCase() === account.toLowerCase()
    ? { result: 'pass' }
    : { result: 'fail', notes: `signed as ${signer}, expected ${account}` }
}

// connect — compare the dApp's account against the wallet's actual account,
// resolved by rdns, never window.ethereum.
// reconnect — reload, assert same rdns + same account, no modal.
// reject — decline in-wallet, assert handled (not hung, not treated as success).
```

## The run loop (sketch)

```ts
for (const dapp of adapters)
  for (const wallet of wallets)
    for (const [flowName, flow] of Object.entries(flows)) {
      const rec = await page.video()            // capture every run
      let outcome
      try { outcome = await flow(page, wallet, dapp) }
      catch (e) { outcome = { result: 'blocked', notes: String(e) } } // rate/geo/down ≠ fail
      if (outcome.result === 'fail') outcome.evidence_url = await saveVideo(rec, dapp, wallet, flowName)
      recordResult({ dapp: dapp.name, wallet: wallet.name, flow: flowName, ...outcome })
    }
// then: node build.mjs
```

## Next session, in order

1. Extract the wallet-driving core from `defi-wallet-e2e` → implement `Wallet` for **MetaMask**.
2. Implement `DappAdapter` for **Aave** (the one it already drives).
3. Wire the four flows against `flows.md`. Run the 4 MetaMask×Aave cells. Watch the video on the reject case especially.
4. Only once those 4 are green/red-with-evidence: add Rabby, then OneKey, then Phantom. Then the next dApp.

One wallet, one dApp, four honest cells first. Expanding a broken runner across 80 cells just produces 80 wrong answers faster.
