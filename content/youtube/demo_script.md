# YouTube / Demo Video Scripts

Month 4+ channel (see 08_Content_Strategy.md). The raw material is already generated on every run: Playwright traces, milestone screenshots, and `pnpm run test:demo` videos.

## Video 1 — "Watch a robot use MetaMask" (3–4 min, the hook video)

- 0:00 Cold open: screen recording, headed run — MetaMask popup appears, seed imports itself, network switches, a supply signs. No talking for 20 seconds; just the uncanny footage.
- 0:20 "Nothing here is mocked. That's a real MetaMask, a real chain, and that USDC really moved."
- 0:45 The problem: why everyone mocks (popup races, headless boot, broken tooling) — 3 fast cuts of error messages.
- 1:30 The suite: connection → lending lifecycle → edge cases. Show the HTML report's named steps ("Supply 100 USDC as collateral").
- 2:30 The one assertion that matters: health factor > 1, read from the node, not the DOM.
- 3:00 CTA: repo link; "if your users sign transactions, this layer is your risk surface — prumada.io".

## Video 2 — "The bug that killed every transaction test" (5 min)
The control-experiment story as a detective narrative. Same tx → viem ✅ / MetaMask ❌. Best content asset we own; also the conference-talk script.

## Video 3 — Trace-viewer walkthrough (screencast, 6 min)
"Time-travel debugging a DeFi transaction" — scrub the trace of a full supply: DOM snapshots, network calls, the two-transaction approve+action dance. Ends on the report artifact in CI.

## Production notes
- OBS + the existing test:demo output; no face needed initially; captions always (engineers watch muted).
- Cut vertical shorts from each: the 20-second cold open IS the short.
- Title formula: concrete + slightly absurd beats keyword-stuffed ("Watch a robot use MetaMask" > "Web3 E2E Testing Tutorial").
