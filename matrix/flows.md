# Flow specifications — what each cell actually tests

A cell is `pass` only if the assertion below holds. Every assertion is **ground truth** — read from the chain, the wallet, or a recovered signature — never from the DOM. "The modal closed" is not a pass. "A green toast appeared" is not a pass. The entire point of the matrix is to measure what mocked suites structurally cannot, so the assertions must be things a mock could never fake.

The four flows are ordered by how badly a mocked provider misrepresents them — `reject` last because it's the one that diverges most.

---

## 1. connect

**Steps**
1. Load the dApp. Trigger its connect UI.
2. Select the wallet **by name via EIP-6963** — assert it is listed by its announced name, not "Browser Wallet" or a legacy guess.
3. Approve the connection in the wallet.

**PASS assertion**
- The account the dApp reports as connected **equals** `eth_accounts[0]` read from *the specific EIP-6963 provider whose `rdns` matches the wallet under test* — not from `window.ethereum`.
- The resolved provider's `rdns` is the one we selected.

**Fail modes this catches**
- dApp binds to `window.ethereum` and connects to whichever extension won the injection race (the OneKey-impersonates-MetaMask case — see `data/wallets.csv`).
- dApp shows an address that isn't actually the wallet's selected account.

**Why a mock can't catch it:** a stubbed `window.ethereum` returns whatever account the test author decided. There is no second wallet to be confused with, so the ambiguity that breaks real multi-extension browsers is invisible.

---

## 2. sign

**Steps**
1. From a connected state, trigger `personal_sign` (or the dApp's SIWE login).
2. Approve in the wallet.

**PASS assertion**
- `recoverMessageAddress(message, signature)` **equals** the connected address.
- Cryptographic identity, computed in the test. Not "the signing modal closed."

**Fail modes this catches**
- Wrong account signs (stale provider after an account switch — the AppKit #5663 class).
- Signature is malformed / over a different message than displayed.
- dApp proceeds as if signed when it wasn't.

**Why a mock can't catch it:** a mock returns a canned signature the test never verifies, or verifies against the same fixture that produced it. The signature and the assertion share an assumption, so the test cannot fail. This is the thesis in one line.

---

## 3. reconnect

**Steps**
1. Connect. Confirm connected.
2. Reload the page.

**PASS assertion**
- Session is restored **to the same wallet** (`rdns` unchanged) and the **same account**, with no connect modal.

**Fail modes this catches**
- Disconnected on refresh (the Safe WA-2790 bug #8307 fixed).
- Reconnected to the *wrong* wallet because identity was resolved by name/flag rather than `rdns`.
- Silent reconnect to a different account.

**Why a mock can't catch it:** persistence and re-discovery run through real extension lifecycle and storage. A mock re-injects the same stub on reload by construction — the reconnect "works" because nothing was ever at risk of not working.

---

## 4. reject

**Steps**
1. Trigger connect (and separately, sign).
2. **Reject** in the wallet — decline the prompt.

**PASS assertion**
- The dApp surfaces the rejection as a **handled** state: returns to disconnected / shows an error / re-enables the trigger.
- It does **not** hang, does **not** spin forever, and does **not** proceed as though the action succeeded.

**Fail modes this catches**
- Promise never rejects → UI hangs.
- Rejection swallowed → dApp acts as if connected/signed.
- No user-visible recovery path; the only fix is a reload.

**Why a mock can't catch it — and why this flow is last:** rejection is where mocked providers diverge most from real ones. A mock's "reject" is a clean, instant `Promise.reject` the author wrote. A real wallet rejection is a user closing a popup after a delay, sometimes via the OS window chrome, sometimes as a distinct EIP-1193 error code, sometimes with the request left dangling. Almost nobody tests it, and it's where users actually lose gas or get stuck. If only one flow were ever run against a real wallet, it should be this one.

---

## Result values

| value | meaning |
|---|---|
| `pass` | assertion above held, with evidence recorded |
| `fail` | assertion did not hold — `evidence_url` **required** |
| `blocked` | couldn't run (rate-limit, geo-block, dApp down) — not a wallet verdict |
| `pending` | not yet tested |
| `n/a` | flow doesn't apply to this dApp/wallet combination |

`blocked` exists because of what CoW's QA flagged: Safe's backend rate- and geo-limits will stop runs that have nothing to do with wallet behaviour. Recording `blocked` honestly — rather than `fail` — is part of not being a hit list.
