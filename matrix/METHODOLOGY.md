# Methodology

How a cell in this matrix is measured, and what a cell does and does not claim.

This document is deliberately separate from the results. You should be able to read it, disagree with the method, and argue with the method — without having to take any individual verdict on trust.

---

## 1. The ground-truth rule

**A cell's verdict is never read from the dApp's UI.**

Every pass assertion resolves against something the dApp cannot fake and the test author cannot pre-decide:

| flow | what the verdict is read from |
|---|---|
| `connect` | `eth_accounts` on the EIP-6963 provider whose `rdns` matches the wallet under test |
| `sign` | `recoverMessageAddress(message, signature)` — the address recovered from the signature itself |
| `reconnect` | the provider's account and `rdns`, compared before and after reload |
| `reject` | whether the dApp reaches a handled state; timing measured, not inferred |

"The modal closed" is not a pass. "A green toast appeared" is not a pass. A spinner that never resolves is a `fail` even if nothing in the console says so.

The DOM is still *recorded* — a missing account chip is a real user-visible symptom and it goes in the notes. It is evidence. It is not the verdict.

## 2. Wallet identity is resolved by `rdns`, never by `window.ethereum`

Every provider is selected through EIP-6963 announcement and matched on its reverse-DNS identifier (`io.metamask`, `io.rabby`, `so.onekey.app.wallet`, `app.phantom`, `com.brave.wallet`).

This is not pedantry. On a browser with more than one wallet installed, `window.ethereum` is a single slot several extensions race to fill, and some of them set other wallets' flags while they're in there. `data/wallets.csv` records the same machine reporting `isMetaMask AND isOneKey` on one date and `isMetaMask AND isRabby` five days later, after a single install and no other change.

So: a suite that resolves the wallet by flag or by name is not testing the wallet it thinks it is testing. Resolving by `rdns` is what makes "we tested Rabby" a statement with a truth value.

## 3. Why a mocked provider structurally cannot produce these results

Not "is worse at." Cannot.

- **`sign`** — a mock returns a canned signature that the test verifies against the same fixture that produced it. The signature and the assertion share an assumption, so the test cannot fail. Recovering the address cryptographically is the only version of this test that can return `false`.
- **`connect`** — a mock is the only provider present. The ambiguity that breaks real multi-extension browsers has no way to exist.
- **`reconnect`** — a mock re-injects the same stub on reload by construction. Persistence "works" because nothing was ever at risk.
- **`reject`** — a mock's rejection is a clean, instant `Promise.reject` the author wrote. A real rejection is a user closing a popup, after a delay, sometimes through OS window chrome, sometimes as a distinct EIP-1193 error code, sometimes leaving the request dangling.

There is also a whole class of behaviour a mock has no analogue for at all: MV3 service-worker lifecycle. Chrome reaps idle extension workers. Both MetaMask and Rabby are MV3. A wallet that gets reaped comes back **locked**, and in-flight requests are dropped. No stub models this, because a stub has no worker to reap.

## 4. Measurement precedes attribution

This is the rule that most changes what gets published.

**A `fail` cell records an observation about a specific dApp + wallet + flow + date. It does not name a responsible party.**

When a flow fails, at least four explanations are live before any work is done:

- **A** — the wallet never emitted the events the dApp was waiting for
- **B** — it emitted them, but late or with a payload the dApp's connector ignores
- **C** — the dApp's connector received them and mishandled them
- **D** — the dApp and the test are holding *different provider objects*, in which case both "the wallet authorised the account" and "the dApp sees nothing" are true and neither product has a bug

D is not exotic. It is the ordinary consequence of one side resolving by `rdns` and the other keeping its own reference. And D is the one that makes a public accusation simply wrong.

So attribution requires a **separate narrowing experiment**, designed to distinguish A/B/C/D, run and recorded before any vendor is named. Until that experiment resolves, the cell says what was seen and stops there. The matrix publishes the observation on the observation's evidence, and the diagnosis on the diagnosis's evidence, and never borrows one's confidence for the other.

Concretely: a cell may read *"wallet authorised `0x…` on the expected chain; dApp rendered no account"* long before anyone is entitled to write *"wallet X does not emit connect events."*

The procedure for the narrowing experiment itself — the ordering rule, the probes that killed each explanation the first time we ran it, and the failure modes we hit while doing so — is written up in [NARROWING.md](./NARROWING.md).

## 5. Environment is part of the result

Every recorded cell carries the CI run that produced it. From that run you can read the wallet version, the extension build, the chain, the commit of the harness, and the full log. A verdict with no run link is not a verdict.

Standing conditions:

- **Chain:** public testnets only. Base Sepolia (`84532`). Never mainnet, never real funds.
- **Wallets:** throwaway accounts, funded with testnet dust and nothing else.
- **Browser:** Chromium, `--headless=new` under xvfb in CI, headed locally. Extensions loaded unpacked from pinned release artifacts.
- **Retries:** disabled on matrix specs. A retried flake is a measurement you no longer understand.

## 6. Result vocabulary

| value | meaning |
|---|---|
| `pass` | the assertion in [`flows.md`](./flows.md) held, with a run link |
| `fail` | it did not hold — `evidence_url` **required** |
| `blocked` | could not run: rate limit, geo-block, dApp down. **Not a wallet verdict** |
| `pending` | not yet tested |
| `n/a` | the flow does not apply to this pair |

`blocked` exists because some runs fail for reasons that have nothing to do with wallet behaviour — a dApp's backend rate-limiting a CI IP, for instance. Recording those honestly instead of as `fail` is not a courtesy. A matrix that scores infrastructure noise as product defects is measuring the wrong thing and will eventually be caught doing it.

## 7. Harness bugs are published too

Most of what looks like a wallet defect is a defect in the thing doing the measuring. The only way this matrix is worth reading is if it is visibly harder on itself than on anyone else.

Every finding below was, at some point, on its way to being reported as a wallet or dApp problem. Each was a bug in this harness:

- **`isVisible()` silently ignores its `timeout` option.** Produced a `reconnect` verdict that flip-flopped between "restored" and "dropped" across runs. Nothing was wrong with the session. Fixed by using `waitFor({ state: 'visible' })`.
- **A label-matching helper awaited its full timeout per candidate label**, so seven labels meant 105 seconds of waiting and the wallet reporting "already processing connect." Read as a wallet concurrency bug. It was our arithmetic. Fixed by polling all labels against one deadline.
- **Chain ID was read from `innerText`** on an approval dialog where the value lives in an `<input>`. `innerText` excludes input values, so the check saw nothing and the harness approved a dialog for the wrong network. Got this field wrong twice, in opposite directions, before matching against both.
- **A wallet promise was awaited with no ceiling.** `page.evaluate` returns a promise with no timeout of its own; when a wallet never answered, a CI job ran to the 60-minute limit and was killed. Now every wallet call has an explicit ceiling and a fallback.
- **The `isVisible()` defect above survived in a second place.** A consent-banner dismissal used the same pattern, so when the banner had not painted yet it was never dismissed, and the next click timed out against an invisible overlay while the target button sat on screen the whole time. Fixing a defect is not the same as fixing every instance of it; this one was found by hitting it again, not by grepping for it.
- **The account used in a `fail` note was read from `window.ethereum`, not from the `rdns` provider** — while §1 of this document, the file's own docblock, and every other resolver in the same file all said `rdns`. The two agreed often enough that nobody noticed. They stopped agreeing the moment a probe showed the announced provider and the legacy slot are different objects on the dApp under test, at which point *which one did we ask* stopped being a detail. A published note read **"provider account=0x…"** for a value the harness had not measured the way it claimed. Now both are read and any disagreement between them is recorded rather than quietly resolved.

  This one is the most instructive of the set, because nothing failed. No test went red, no log said anything was wrong, and the number in the note was even *correct*. It was the **label** that was false. A measurement that is right by luck and described wrong is indistinguishable from a sound one until the luck runs out — which is an argument for stating your method publicly in enough detail that your own code can be caught contradicting it.

### The one that got closest to a vendor's inbox

**A finding was withdrawn minutes before it was filed, because the evidence
disproving it had been sitting in the output directory since the first run.**

The claim was that a dApp, on declining a network-switch prompt, destroyed the
connection and left the user with *"no error, no retry affordance, and no recovery
short of a page reload."* It reproduced on a clean profile. It reproduced on the
live deployment the same morning. The environment was documented, the repro script
was published, the disclosure date was set, and the notification was written.

The screenshot showed the dApp displaying **"Request Cancelled — you cancelled the
request, click above to try again"**, with the connect button restored.

The instrument had checked one thing: whether an account chip was visible. It
wasn't, and that was true. From that single true fact, a much wider claim about
the entire interface state was written — no error, no banner, no retry, no
recovery — and none of it was ever measured. A screenshot was captured on every
run. Nobody opened one.

Three things follow:

1. **An absence proves the absence of the thing you looked for, and nothing else.**
   "No account chip" is not "no error message". Every additional clause is a new
   claim needing its own evidence.
2. **Automated checks narrow attention.** A programmatic assertion answers exactly
   the question asked, which makes it easy to stop asking others. The screenshot
   existed *because* someone anticipated this; it was ignored anyway, seven runs
   running.
3. **The strongest-feeling findings deserve the most scepticism.** This one had
   clean reproductions, a fresh profile, a live-deployment confirmation and
   verbatim dialog captures. All of that was real. None of it touched the sentence
   that was actually wrong.

The 10-working-day disclosure window is often described as protecting the vendor.
It also protects us: it creates a gap between *being certain* and *being public*,
and this finding died in that gap rather than in a stranger's issue tracker.

### The retraction this section was built for

**A published `fail` cell was withdrawn because the harness was not measuring both wallets the same way.**

One wallet's flow declined any chain-switch request that wasn't for the chain under test — a safety rule added after an earlier run silently approved the wrong network and recorded results against it. The other wallet's flow blind-approved whatever dialog appeared, with no chain check at all.

The dApp asks for a chain switch during connect. So one column rejected that request and lost its connection; the other accepted it and kept one. Same dApp, same behaviour, two harness policies, two verdicts — and the difference was written down as a difference between the *wallets*.

It survived a CI run, a green suite, and a written cell note. It was found only because the narrowing experiment printed the dApp's own dialog contents, at which point the asymmetry was obvious in a way it had never been while reading the code.

Three things follow, and they are now rules:

1. **Any harness policy that can change a verdict must be identical across every column, or the columns are not comparable.** A per-wallet safety rule is a per-wallet measurement bias.
2. **A cell that passes is not thereby validated.** The other wallet's `pass` in the same flow is now flagged pending re-measurement — not retracted, because it has not been shown wrong, but not trusted either, because it has not been shown right. Asymmetry contaminates both sides; only one of them looks like a problem.
3. **The first real finding this matrix produced was against itself.** That is the outcome the process is for. A matrix that has never retracted anything has either been lucky or has not been looking.

And one that matters more than the rest, because it is the one that nearly got published:

- **A wallet's onboarding flow appeared not to accept programmatic `fill()`** — a genuinely publishable claim about a shipped product, and one I was ready to make. A controlled A/B/C run showed it was a **timing** problem in our own code: the same `fill()` worked with a settle delay before the next step. The claim was false. It never left the repo, because the rule in §4 is a rule and not an aspiration.

If you find an error in a published cell, open an issue on the harness repository. Corrections are recorded here in this section, not quietly patched.

## 8. Right of reply

No cell is published as a finding until the affected vendor has had 10 working days to respond, and their response is published alongside the cell — in full, unedited, whether or not it is flattering to the matrix.

The full policy, the notification template, and the disclosure log are in [`DISCLOSURE.md`](./DISCLOSURE.md).

---

*Questions about method, or a disputed cell: open an issue, or contact [andre@prumada.pt](mailto:andre@prumada.pt).*
