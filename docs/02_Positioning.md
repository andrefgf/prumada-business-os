# 02 — Positioning

## Positioning statement

**For** Web3 teams whose users sign real transactions, **Prumada** runs **wallet-layer audits** — driving real wallets against real chains, with no mocks — so that a frontend bug never costs a user funds. **Unlike** generalist QA agencies with a "blockchain page", we do only this, we've published the hardest parts open-source, and you can read our test suites before you hire us.

## The category we occupy

Not "QA services". Not "blockchain testing". Not, in fact, QA at all. The category is:

> **Wallet-layer audit** — the same rigour your contracts already receive, applied to the layer that actually builds, signs and submits the transaction.

Owning a micro-category beats competing in a big one. Every competitor says "Web3 QA". Nobody says "we audit the wallet layer, which is where your suite gave up and started mocking."

## Why "audit" and not "QA" — the asymmetry the whole business rests on

This is a deliberate choice of word, and it is the most important sentence in this document.

| | Smart-contract audit | Frontend / wallet testing |
|---|---|---|
| Budget line | **Exists. Normalised. Six figures.** | Does not exist |
| Board-legible | Yes — effectively required to launch | No |
| Who signs it off | CTO or founder, without hesitation | Nobody, because it isn't a line item |
| Where users actually lose money | Rarely | **Routinely** |

Teams pay six figures to audit code that, in the overwhelming majority of cases, works. They pay nothing to test the layer where users actually connect, sign, get confused, lose gas and churn. That asymmetry is the entire opportunity.

"QA" reads as headcount, which is the hardest thing in the world to sell to a team that isn't hiring. "Audit" carries an existing budget, an existing procurement path, and an existing expectation of fixed scope, fixed price and a written report. The work is identical. The word decides whether there is money behind it.

**The pitch is one sentence:**

> *"You audited the contract. The contract isn't where your users are losing money — the wallet layer is, and nobody has looked at it."*

## The AI objection — and why it strengthens the case

Every buyer will think it, so state it plainly before they do:

> *"My team can generate a Playwright suite that drives MetaMask in an afternoon. Why pay you?"*

**They can.** That is true, it is not going away, and pretending otherwise loses the room.

But AI made writing tests cheap and made **trusting results expensive**. Plausible
test code at scale produces plausible results at scale, and nobody has time to
audit whether a green suite means anything.

The evidence is our own build log. Writing the harness took hours. These took
days — and every one of them left a **green suite**:

| What happened | What it looked like |
|---|---|
| `isVisible()` silently ignores its timeout | a cell verdict that flip-flopped between runs |
| One wallet's harness declined a chain prompt, the other approved it | a wallet difference that did not exist — published, then retracted |
| The verdict function reported "notify the wallet vendor" | …against a wallet with no accounts in it |
| Seven experiments to attribute one finding | the answer turned out to be "neither vendor" |

A model would have written every one of those bugs. It would not have caught
them, because catching them required **suspecting a green result**.

### What a client with AI still cannot easily buy

1. **A suite that is capable of failing.** Ask any model for a wallet test and you
   will mostly get a mocked provider — it is what the training data is full of and
   what makes the test pass. A mocked signature is verified against the fixture
   that produced it, so it *cannot* fail. The client gets permanent green on
   precisely the class of bug they were worried about.
2. **Attribution.** When the suite says "wallet X is broken", what happens next?
   Ship? Email the vendor? Getting that wrong in public is expensive; getting it
   right is a discipline, not a prompt. See `matrix/METHODOLOGY.md` §4.
3. **Tacit knowledge of where the lies live.** MV3 service workers get reaped and
   the wallet returns *locked*. `window.ethereum` reported two different wallets on
   the same machine five days apart. None of this is in documentation, and all of
   it turns a green suite into a lie.
4. **Third-party attestation.** A team's own suite saying "we're fine" is a
   self-assessment. Nobody asks an audit firm *"why not just run Slither
   yourselves?"* — because self-attestation is worth nothing to whoever carries
   the risk.

### Where the objection is right

Concede this out loud. It buys the rest.

- If the client wants **more coverage**, AI wins on price. Do not compete there.
- The public matrix is **marketing, not billable work**.
- One specialist **cannot be the release gate** for many clients at once.

### The line

> *"Your team can build this in an afternoon. They'll get a green suite. The
> question is whether green means anything — and the usual way you find out is
> that a user loses funds."*

## What we are actually selling

Not tests. **A trustworthy answer to: does the wallet layer work, and who says so.**

The commercial framing came from a champion, unprompted (CoW, 2026-07-21): their
manual wallet regression pass runs **up to 4 hours on a quiet release, 1–2 days
after a refactor** — by hand, by one person, every release. She volunteered that
it *"annoys me a lot"*.

That is not a testing gap. It is a **release gate with a bus factor of one**, and
it gets slowest exactly when risk is highest.

**Do not lead with hours saved.** Hours saved invites a comparison with a $200/month
AI subscription, and that comparison is lost before it starts. Lead with: every
release waits on one person; the pass gets longer after precisely the changes most
likely to break something; and skipping it is where incidents come from.

## Who buys, and who merely agrees

A distinction worth being disciplined about, because getting it wrong burns months.

| Role | Who | Reality |
|---|---|---|
| **Champion** | QA / SDET / test engineer | Feels the pain daily. Validates the technical claim instantly. Has the ear of the buyer. **Has no budget and cannot sign.** |
| **Economic buyer** | Head of Engineering, VP Eng, CTO, founder | Controls the spend. Does not feel the pain directly. Needs the champion's validation before acting. |

Champions are reached free, at scale, on GitHub and LinkedIn — they accept peers. Buyers are reached *through* champions. Every champion conversation should eventually arrive, unforced, at: **"Who owns the wallet layer end to end here?"**

Selling to a champion feels like progress and produces nothing. Reaching a buyer without one produces a cold pitch that gets ignored. Both are needed, in that order.

## The enemy (what we position against)

1. **Mocked wallet tests.** A test that stubs `window.ethereum` proves the frontend renders — not that a user can transact. This is the industry default and it is theater.
2. **DOM-only assertions.** A row appearing in the UI is not settlement. We read balances from the node.
3. **"We have Synpress set up."** Synpress 4.x pins a MetaMask that can't broadcast on modern testnets; most teams discover this after weeks. We've already replaced its runtime and documented every failure mode.
4. **The afternoon suite.** A wallet suite generated with AI in a day, mostly mocked, permanently green. This is now the most common competitor and the most dangerous, because it *feels* like the problem was solved. It is the same enemy as (1), arriving faster and with more confidence behind it.

## Proof points (in order of strength)

1. **[defi-wallet-e2e](https://github.com/andrefgf/defi-wallet-e2e)** — public suite driving a real MetaMask through the full Aave v3 lending lifecycle, every transaction really signed and settled, green in CI. The README documents the broken-toolchain workarounds no one else has published.
2. **The control experiment** — isolated a MetaMask RPC-mangling bug from dApp/chain/RPC by replaying the identical transaction through viem. This is the level of diagnosis clients are buying.
3. **The negative-case philosophy** — "an over-sized supply must be blocked *before it reaches the wallet*; a UI that lets the chain revert has already cost the user gas." This sentence closes deals with engineers.
4. **The published retraction** ([`matrix/METHODOLOGY.md` §7](../matrix/METHODOLOGY.md)) — a failing result was published against a wallet, found to be caused by an asymmetry in our own harness, and withdrawn *before any vendor was contacted*, with the retraction published rather than quietly patched. For a buyer whose real fear is being embarrassed in front of their own users or vendors, this is worth more than any finding. **Nobody opens a cold message by telling you they were wrong**, which is also why it cannot be pattern-matched to a pitch.
5. **The disclosure policy** ([`matrix/DISCLOSURE.md`](../matrix/DISCLOSURE.md)) — 10 working days, both parties notified (dApp *and* wallet, not just the suspect), their reply published unedited. This is what makes the matrix a resource people cite rather than a hit list people sue.

## Messaging by audience

| Audience | Lead message |
|---|---|
| CTO / Head of Eng | "Your contracts are audited. Your frontend — the thing that builds the transactions — is not. That's where users actually lose money." |
| Frontend lead (Champion) | "We test with a real MetaMask in CI. Yes, headless. Yes, it's as painful as you think — we've published how." |
| Wallet-infra companies | "Every SDK release, we run your quickstarts against real dApps on real chains and tell you what broke before your customers do." |
| Ecosystem foundations | "Open-source wallet-testing tooling for your ecosystem, plus audits for your flagship apps." |

## Competitive map

| Competitor type | Examples | Their weakness | Our line |
|---|---|---|---|
| Generalist QA agency w/ web3 page | BugRaptors, QACraft, Kualitatem, Alphabin | Body-shop model; no published wallet-layer work | "Ask them to show you a passing CI run with a real wallet." |
| Web3-specialist agency | Test3 Labs | Broad (API/contracts/UI); staff-aug model | We are narrower and deeper: the wallet layer only |
| Premium E2E platform | QA Wolf (web3 vertical) | Expensive, US-centric, platform lock-in | Senior specialist, no platform, you own the suite |
| Internal QA | — | Wallet layer defeats generalists (documented) | Augmentation, not replacement |
| **AI-generated suite** | Claude / Cursor / Copilot in-house | Mostly mocks the provider; permanently green; nobody audits the instrument | "You'll have that suite by Friday. Who checks whether green means anything?" |

## Brand

- **Name story:** *Prumada* — Portuguese for plumb line. The instrument that proves a structure is true. Verification, not decoration.
- **Voice:** engineer-to-engineer, specific, honest about costs and limitations (the repo's "~20 minutes because we don't mock — that's the honest cost" tone). No growth-hacker language.
- **Visual cue:** plumb line / vertical
- **Tagline candidates:**
  - *Prumada — wallet flows, verified on-chain.*
  - *We test what your users actually do: sign.*
  - *No mocks. Real wallets, real chains, real assertions.*
