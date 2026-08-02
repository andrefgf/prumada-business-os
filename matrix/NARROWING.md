# The Narrowing Experiment

**Status:** public methodology document.
**Pairs with:** [METHODOLOGY.md §4](./METHODOLOGY.md) (measurement precedes attribution) and [§7](./METHODOLOGY.md) (harness bugs are published too). Disclosure gate: [DISCLOSURE.md](./DISCLOSURE.md).

A `fail` cell in the matrix records an observation: this dApp, this wallet, this flow, this date. It does not name a responsible party. Getting from *observation* to *attribution* requires a separate, recorded procedure. This document is that procedure, written from the first time we ran it end to end — on the Aave connect-flow failure — not from theory. The mistakes we made while running it are included deliberately: they are the part most likely to save the next person.

---

## The shape

### 1. Enumerate every explanation before testing any

When a cell fails, write down the complete list of explanations that could produce the observed failure — **before running a single probe**. §4 of METHODOLOGY.md gives the standing minimum for an event-delivery failure:

- **A** — the wallet never emitted the events the dApp was waiting for
- **B** — it emitted them, but late or with a payload the dApp's connector ignores
- **C** — the dApp's connector received them and mishandled them
- **D** — the dApp and the test are holding **different provider objects** — in which case "the wallet authorised the account" and "the dApp sees nothing" are both true and *neither product has a bug*

Plus the one that is always on the list, whatever the failure:

- **H** — the harness itself is asymmetric or wrong

Why enumerate before probing? Because the first probe result anchors you. Hypotheses generated after seeing output are hypotheses that fit the output you happen to have, and the list stops growing the moment one feels satisfying. Close the list before the evidence starts arriving.

### 2. Test first the hypothesis that would make a public claim wrong

Not in order of likelihood. Not in order of convenience. First test the explanation which, if true, makes any public attribution **false**.

In the Aave case that was **D**. If the dApp and our harness held different provider objects — the ordinary consequence of one side resolving by `rdns` and the other keeping its own reference — then the wallet emitted correctly, the dApp listened correctly, and the only broken thing was our instrumentation. Any accusation published before killing D would have been an accusation against an innocent party.

This ordering is the whole point. The expensive error in this business is not a slow investigation; it is a wrong public claim. So the sequence retires wrongness-of-claim risk in strictly decreasing order:

1. **H / D** — "the comparison isn't real": harness asymmetry, provider identity, injection races. Nobody-at-fault explanations die first.
2. **A** — "the wallet emits nothing."
3. **B** — "the wallet emits, but late or malformed."
4. **C** — "the dApp mishandles a correct, timely event" — only reachable after every explanation above it is dead.

### 3. Kill each hypothesis with a measurement, never with an argument

Each explanation is retired by a **specific probe whose command someone else can re-execute** — never by reasoning about what the code "must" do. How each died in the Aave case:

- **D (different provider objects)** — an identity probe capturing object references on both sides of the boundary, compared from both directions and on more than one channel — not a single equality check trusted on sight (see failure mode 1: this hypothesis nearly killed *us* first). This is also the probe that exposed that the announced (`rdns`) provider and the legacy `window.ethereum` slot are different objects on the dApp under test — the fact behind the §7 entry about a `fail` note labelled with the wrong provider.
- **A (emits nothing)** — a raw listener attached directly to the provider, below the dApp's frameworks and below our own verdict logic, observing the event arrive. Absence claims need the lowest-level observation available; anything higher in the stack can eat the event and manufacture a false "nothing."
- **B (late or malformed)** — timestamps and full payloads recorded at that raw listener, diffed against the spec and against the dApp's subscription window. "It looked on time" is not a measurement; a logged delta in milliseconds is.
- **C (dApp mishandles it)** — the survivor. Note the asymmetry: C is never proven directly. It is what remains when H, D, A, B have each been killed by a measurement, **plus** a positive minimal reproduction: a correct, timely event demonstrably failing to produce the expected dApp state.

An argument may accompany a measurement. It cannot replace one. The moment you write "this can't be the cause because…" — stop, and design the probe that would show it.

### 4. Attribution still goes through disclosure

A completed narrowing experiment produces a *candidate* attribution, not a finding. It goes through [DISCLOSURE.md](./DISCLOSURE.md): every affected party — dApp **and** wallet, not only the suspected one — gets 10 working days and unedited right of reply before anything is published as a finding.

---

## The failure modes

All three happened to us during the first execution of this playbook. They are the valuable part of this document.

### 1. Concluding from a single line of output

Testing D, we ran an identity check between the provider our harness resolved and the provider object the dApp held, got one boolean back, and very nearly published "different provider objects" on the strength of that single line.

The boolean was real; the conclusion was not. A single observation *compatible* with a hypothesis is not a measurement *of* that hypothesis. Identity checks in particular return `false` for reasons unrelated to what you think you are measuring: proxies and wrappers around one underlying object, comparison across execution contexts, a probe that reads at the wrong moment in the injection sequence.

**Rule:** a hypothesis is confirmed or killed only by a probe designed to *discriminate* it from its neighbours, run enough ways to exclude the boring explanations for the same output. One line of output ends a hypothesis only when the probe was built so that no other hypothesis could have produced that line.

### 2. The verdict function that was confidently wrong about nothing

Our verdict logic classified probe output by regex. The output format had drifted; the regex silently matched nothing; the function fell through to a default branch and printed a fluent, confident, **wrong** verdict — with no indication it had matched zero of the patterns it existed to match.

The dangerous property was not the bug but the *fluency*. The output read exactly like a real verdict, and nothing downstream could tell the difference — including us. This is the same species as the §7 finding where nothing went red and only the label was false: a result that is wrong (or right by luck) while looking sound is invisible until the luck runs out.

**Rule:** verdict code must fail loudly on unrecognised input. "Matched nothing" is never a branch that produces a verdict; it is a branch that produces an error. Every classifier used in a narrowing experiment gets a negative control — feed it garbage and confirm it *refuses* — before its output about real data is trusted.

### 3. The probe that mutated what it measured

One probe, in the course of observing a wallet profile, wrote to it — mutating the very profile whose behaviour it was measuring. Every subsequent probe then measured a profile the previous probe had altered. That invalidates not one reading but the ordering logic of the whole experiment: step N's "measurement" was partly step N−1's side effect.

**Rule:** probes are read-only with respect to the thing under measurement, and that is *verified*, not assumed — snapshot the measured state before and after the probe and diff it. A probe that must mutate runs last, or against a disposable copy, and the mutation is recorded in the run log.

This is METHODOLOGY.md §7's symmetry rule in miniature: a probe that changes its subject is a per-run measurement bias, exactly as a per-wallet safety rule is a per-wallet measurement bias.

---

## Checklist

Copy into the run record of every narrowing experiment:

```
Cell: {dApp} + {wallet} + {flow} + {date}      Run link: {…}

[ ] 1. All explanations enumerated BEFORE any probe — at minimum A/B/C/D from
       METHODOLOGY.md §4 plus H ("our harness is wrong"). List closed.
[ ] 2. Ordered by would-make-a-public-claim-wrong (H/D first), not by likelihood.
[ ] 3. Each explanation retired by a named, re-executable probe; command recorded.
       Nothing retired by argument.
[ ] 4. No conclusion rests on a single line of output; discriminating probes only.
[ ] 5. Verdict/classification code has a negative control on record
       (garbage in → refusal out, never a fluent default branch).
[ ] 6. Every probe verified read-only via before/after state diff, or its
       mutation recorded and sequenced last / against a copy.
[ ] 7. Survivor supported by a positive minimal reproduction, not elimination alone.
[ ] 8. Candidate attribution routed through DISCLOSURE.md (all affected parties,
       10 working days, unedited right of reply) before publication.
```

A narrowing experiment with an unchecked box is not finished, and its cell remains an *observation*.
