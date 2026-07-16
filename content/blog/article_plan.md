# Blog Article Plan

One article / 2 weeks. Each answers one search query *completely* (SEO clusters in `docs/09_SEO.md`). Cross-post dev.to + Hashnode with canonical.

## Article 1 — THE FORTRESS (write first, ~3,000 words)

**"E2E testing MetaMask with Playwright in 2026: the complete failure-mode catalog"**
Target queries: synpress not working / synpress headless / metamask e2e playwright / metamask popup not appearing

Outline:
1. Why wallet E2E is where suites give up (and start mocking)
2. The state of the tooling: what Synpress 4.x actually still does (one function)
3. Failure mode #1: the pinned MetaMask can't broadcast (the RPC-mangling bug + the viem control experiment)
4. Failure mode #2: headless has no popup window — drive notification.html yourself
5. Failure mode #3: `load` never fires on MetaMask pages; reload() has no timeout
6. Failure mode #4: the 30s boot that reloading restarts
7. Failure mode #5: closing the notification window = rejecting the transaction
8. Failure mode #6: Blockaid's two stacked warning modals on testnets
9. The architecture that survives: selectors.ts / metamask-actions.ts, wallet cache with self-verification
10. Full working example (the repo) + when to bring in a specialist (one soft paragraph)

## Article 2 — "Reading the chain, not the DOM: on-chain assertions for dApp tests with viem"
Queries: on-chain assertions / test dapp transactions / verify transaction settled test
Key move: the health-factor assertion story (borrowing must produce HF > 1; more debt must lower it).

## Article 3 — "How to test a dApp's wallet connection flow properly"
Queries: test wallet connection / dapp connect flow testing
Cover: cold connect, reject, disconnect, add-network/switch-network handshake, asserting the wallet lands on the right chain.

## Article 4 — "The two-transaction trap: ERC-20 approve + action flows in E2E tests"
Queries: erc20 approve test / approval flow testing
The stacked-buttons trap (approvalButton vs actionButton, one enabled at a time).

## Article 5 — "Anatomy of a frontend incident: how UI bugs cost users real funds"
Commercial-intent article for Owners. Public incidents (DNS hijacks, malicious approval UIs, wrong-network sends), each mapped to the test that would have caught it. CTA: the Wallet Flow Audit.

## Article 6+ backlog
- "Testing wallet flows on a chain fork: when testnets aren't enough"
- "MetaMask's Blockaid scanner vs. your test suite"
- "What 'green in CI' means when every test signs real transactions" (the preflight pattern)
- "Wallet E2E for embedded-wallet SDKs: the integration-matrix approach" (Segment-B magnet)
