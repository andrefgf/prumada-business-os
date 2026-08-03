# Disclosure policy

The rule that decides whether this matrix is a resource or a hit list.

---

## The policy

**No cell is published as a finding until the affected vendor has had 10 working days to respond, and their response is published alongside the cell.**

That is the whole rule. What follows is how it is applied so that it is predictable rather than discretionary.

### Who gets notified

Every party the cell touches — because a failing cell has at minimum two of them and usually does not yet know which is responsible (see [`METHODOLOGY.md` §4](./METHODOLOGY.md#4-measurement-precedes-attribution)).

A failing `connect` cell for *dApp D + wallet W* means **both D and W are notified**, at the same time, with the same evidence, before either is named anywhere public. Notifying only the party you suspect is how you get a correction published about yourself.

### What the notification contains

1. The exact cell: dApp, wallet, version, chain, flow, date.
2. The reproduction — a public CI run link, or a runnable script.
3. **The observation, stated as an observation.** Not a diagnosis, unless a narrowing experiment has been run and is attached.
4. The competing explanations still live, named explicitly.
5. What we intend to publish, in the words we intend to publish it.
6. The date it goes public.
7. An offer: correct us, and the correction is published in full.

Point 3 is the one that gets skipped by everyone doing this badly. A vendor who opens a report that already blames them stops reading and starts drafting a legal reply. A vendor who opens a report that says *"here is what we measured; here are the four things it could be; we have not concluded"* answers the technical question — which is the point of sending it.

### The clock

- **Day 0** — notification sent to all affected parties.
- **Day 0–10** — vendor may reply, fix, dispute, or ask for more time.
- **A request for more time is granted.** Once, by default, for a stated reason and a stated new date. A vendor actively working a fix is the outcome this whole exercise exists to produce; punishing them with a deadline would be self-defeating.
- **Day 10** — the cell publishes with whatever response arrived.
- **No response** is recorded as `no response as of <date>`. Neutrally. Silence is not evidence of anything; teams are busy, and inboxes are inboxes.

### If the vendor disputes it

The dispute is published in full, unedited, alongside the cell. If they show the measurement was wrong, the cell is corrected, the correction is logged in [`METHODOLOGY.md` §7](./METHODOLOGY.md#7-harness-bugs-are-published-too), and the retraction is at least as prominent as the original.

There is no version of this where a disputed cell stays up unchanged and the dispute is a footnote.

### If they fix it

The cell is re-run and updated, and the record keeps both states with their dates. "Failed on 2026-07-30, fixed in v1.2.3, passing on 2026-08-14" is more useful to a reader than either half alone — and it is the version a vendor is happy to be in.

### What is never published

- Anything reachable only through a real user's funds, keys, or account.
- Anything found outside the documented flows in [`flows.md`](./flows.md).
- Anything that reads as a security disclosure rather than a compatibility observation. **Those do not go in the matrix at all** — they go to the vendor's security contact, privately, on the vendor's own timeline, and this document does not govern them. A wallet that fails to show an account is a compatibility finding. A wallet that leaks a key is not, and no publication deadline applies to it.

### Testing conditions

Public testnets only. Throwaway accounts, testnet dust, never mainnet, never real funds. Nothing here requires a vendor to trust that a stranger behaved responsibly with money.

---

## Disclosure log

Every notification sent, and its outcome. Appended to, never rewritten.

| # | cell | parties notified | sent | due | outcome |
|---|---|---|---|---|---|
| — | *none yet* | | | | |

**Resolved without notification — the finding was against us:**

- `Aave + Rabby + connect` (base-sepolia). Recorded `fail` on 2026-07-30, **retracted the same day, before anyone was notified.** The narrowing experiment showed the wallet was doing everything correctly and the verdict came from an asymmetry in our own harness. The cell is now `blocked`. Full account in [`METHODOLOGY.md` §7](./METHODOLOGY.md#7-harness-bugs-are-published-too).

  This is what the policy is for. Under a "publish first, correct later" model, a vendor would have spent a week answering for a defect that was ours.

**Withdrawn before notification — 2026-08-03:**

- **The Aave network-switch finding.** Prepared for filing, disclosure date set,
  reproduction script published — and withdrawn on the evening it was due to go
  out. The central claim (*"no error, no retry affordance, no recovery short of a
  reload"*) was disproved by a screenshot that had been in the output directory
  since the first run. The interface does show an error and does offer a retry.

  Two facts survive and neither is a defect: the Base Sepolia market requests a
  switch to Avalanche Fuji, and declining it ends the wagmi connection. Being
  returned to a disconnected state with a retry button, after cancelling a
  connection request, is defensible behaviour.

  Full account in [`METHODOLOGY.md` §7](./METHODOLOGY.md#7-harness-bugs-are-published-too).

  **Nobody was notified, so nobody had to answer for it.** That is what the gap
  between being certain and being public is for.

**Previously in narrowing (now closed by the above):**

- **Aave requests a switch to Avalanche Fuji (chain 43113) while displaying the Base Sepolia market.** Reproduced across runs; the add-chain dialog's own fields were captured verbatim. Two consequences follow, and the second is the more interesting one:
  1. Comply, and the wallet ends up on a network the user did not select.
  2. Decline, and the dApp's connector destroys the connection outright — empty connection set, no wrong-network state, no recovery path short of a reload.

  Wallet-independent: nothing here is specific to any wallet, and no wallet is at fault in either branch.

  **Confound ruled out 2026-07-30.** The profile was deleted and rebuilt from scratch; the behaviour reproduced identically on first contact, with no prior session. The interface's own configuration, read from storage on that clean profile, lists its testnet chains as `[43113, 84532, 421614, 534351, 11155111, 11155420]` — Fuji first, Base Sepolia second — and the connector's default chain is already `43113` before any connection exists. The market parameter selects the displayed market; it does not set the connector's chain.

  (The storage dump had been filtered to keys matching wallet-ish names, which would have hidden the key holding the answer. It now dumps everything.)

  **Ready to notify — `aave/interface`. Not yet filed.** Framing matters here and is worth getting right rather than fast: the *trigger* is the default-chain behaviour, which may well be intended design and is Aave's call to make. The *finding* is what happens when a user declines — an established connection is destroyed, with no wrong-network state and no recovery path short of a reload. The issue leads with the second and mentions the first as context. Leading with "you request the wrong chain" invites a defensible "that's our default"; leading with "declining a prompt silently disconnects the user" is the part that is hard to argue with and the part users actually hit.

  No wallet is implicated in either branch, so no wallet vendor is being notified.

---

*Contact for anything in this document: [andre@prumada.pt](mailto:andre@prumada.pt)*
