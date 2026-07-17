# LinkedIn Posts

Strategy in `docs/08_Content_Strategy.md`. First three fully drafted; publish Fridays; one idea, one artifact, one soft pointer.

---

## Post 1 — Launch (publish first)

Every transaction in this test suite is really signed and really settles on-chain.

No mocked window.ethereum. No stubbed responses. A real MetaMask extension, driven by Playwright, through the full Aave v3 lending lifecycle: supply → borrow → repay → withdraw. The assertions don't check the DOM — they read balances back from the node.

Why so stubborn about it? Because a mocked wallet test proves your frontend renders. It proves nothing about whether a user can transact — and the gap between those two is where users lose gas, and sometimes funds.

The honest cost: the lending suite takes ~20 minutes. MetaMask needs ~30s to boot its popup for every interaction in headless, and an ERC-20 supply is two on-chain transactions. I'll take 20 slow honest minutes over 2 fast dishonest ones.

Everything — including all the ways the standard tooling is broken — is public: github.com/andrefgf/defi-wallet-e2e

I'm building Prumada around exactly this layer: wallet flows, verified on-chain. If your users sign transactions, that layer is your risk surface.

---

## Post 2 — The Synpress autopsy

The standard tool for testing MetaMask ships a MetaMask that can't broadcast transactions.

Synpress 4.1.2 pins MetaMask 13.13.1. On Base Sepolia, that version mangles the RPC payload — "failed to decode param in array[0]" — on an endpoint viem talks to happily. Your dApp just says "Transaction failed." Every transaction test: dead on arrival.

That was the first of six things I had to replace:
- the wallet-setup CLI (won't run on Windows, hot-loops under WSL)
- the fixtures (never type the password headless — pass headed, fail in CI)
- importWallet (targets an onboarding flow that no longer exists)
- connectToDapp / switchNetwork (target elements MetaMask's redesign deleted)

What's left of Synpress in my suite: one function. defineWalletSetup, which hashes a config.

Not a complaint — an inventory. When the standard tool is this broken, "we have wallet tests" usually means "we have mocks." Worth checking which one your suite is.

Full catalog + working replacements: github.com/andrefgf/defi-wallet-e2e

---

## Post 3 — The control experiment
*(Close with the upstream report: https://github.com/MetaMask/metamask-extension/issues/44598 — "Reported upstream; issue #44598." It's the payoff line.)*

The faucet said "Transaction failed." Everyone's instinct: the contract reverted. The chain's congested. The RPC is flaky.

Instead of guessing, I intercepted the exact eth_sendTransaction payload the dApp handed to MetaMask, verified it was well-formed, and replayed the identical transaction through viem — same chain, same RPC, same wallet.

viem: success, immediately.
MetaMask: failure, every time.

Same inputs, one variable changed. That isolates the bug to the wallet — not the dApp, not the chain, not the RPC. And it justified upgrading MetaMask against the version the tooling pins.

This is what debugging web3 frontends actually requires: the discipline to change one variable. The stack has too many layers for vibes.

(The surviving harness is scripts/mint-test-tokens.ts in the repo.)

---

## Idea backlog (skeletons — one per Friday)

4. "Your contracts are audited. Your frontend isn't." — the risk-transfer post for CTOs.
5. MetaMask headless: no popup window exists; `load` never fires; 30s boot that reloading restarts. Three fixes.
6. The negative case that matters: an oversized supply must be blocked *before it reaches the wallet* — a UI that lets the chain revert already cost the user gas.
7. Blockaid flags legit testnet contracts as "Malicious address" and stacks two warning modals — and your automation has to handle both (and must NOT copy that pattern near mainnet).
8. "You cannot fully repay a loan with only what you borrowed" — interest accrual vs. naive assertions.
9. Why the suite proudly takes 20 minutes (the honest cost of not mocking).
10. Build-in-public: the lead-scoring engine I built instead of buying a sales tool (repo tour).
11. The chain is persistent: assertions must hold on any wallet state, not a pristine one.
12. One file to fix: the selectors.ts discipline that survives UI redesigns.
