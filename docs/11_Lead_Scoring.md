# 11 — Lead Scoring

Implemented in `automation/lead-scorer/` — this doc defines the model; the script applies it to `crm/companies.csv`.

## Score = Fit (0–50) + Signal (0–50), threshold: contact at ≥60

### Fit score (slow-changing; re-check quarterly)

| Factor | Points | Rationale |
|---|---|---|
| Segment A or B (`01_ICP.md`) | +15 | Core ICP |
| Segment C or D | +8 | Secondary |
| Funded ≤ 24 months OR clear revenue | +10 | Can pay |
| 5–50 engineers | +10 | Big enough to buy, small enough to decide fast |
| >50 engineers | +5 | Buys, but slower |
| Active GitHub org (commits in last 30d) | +10 | Ships → breaks → needs us |
| Uses MetaMask/EVM wallet stack (wagmi, viem, walletconnect, web3modal, rainbowkit) | +5 | Direct tooling overlap with our proof |

### Signal score (fast-decaying; refreshed by automation weekly)

| Signal | Points | Decay |
|---|---|---|
| Wallet-related PR merged (deps: wagmi/viem/walletconnect/metamask/rainbowkit/web3modal/synpress) | +20 | −5/week |
| New chain or market deployment announced | +15 | −4/week |
| Funding round closed | +15 | −2/week |
| Frontend or QA job posting live | +10 | while open |
| SDK major release (Segment B) | +15 | −5/week |
| Public frontend incident | +20 | −10/week (move fast, be tactful) |
| Wallet-testing complaint by team member (X/GitHub) | +25 | −15/week (same-day response) |

### Modifiers

- Existing warm connection to anyone at the company: ×1.3
- Previously went dormant <90 days ago: score 0 (cooling period)
- Disqualifier hit (`01_ICP.md`): score 0 permanently, mark `dq` with reason

## Bands

| Score | Band | Action |
|---|---|---|
| 80+ | 🔥 Hot | "Finding first" play — invest the 90 min |
| 60–79 | Warm | Standard signal sequence this week |
| 40–59 | Watch | Monitor; no touch until a signal fires |
| <40 | Cold | Database only |

## Data fields required per company (schema of `crm/companies.csv`)

`company, website, category, segment, hq_region, funding_stage, funding_last_24mo, est_engineers, github_org, github_active_30d, wallet_stack, x_handle, careers_url, engineering_blog, fit_score, signal_score, total_score, band, status, last_signal, last_signal_date, last_contact_date, owner_notes`

## Sourcing the database (target: 500 companies by month 6)

- Seeded: ~60 companies in `crm/companies.csv` (built July 2026 — **funding/size fields are best-effort estimates; verify before quoting them in outreach**).
- Growth sources: DeFiLlama protocol lists (frontend teams), chain ecosystem pages (Base/OP/Arbitrum "apps" directories), wallet-SDK customer showcases, ETHGlobal finalists, funding announcements (weekly), conference sponsor lists.
- Rule: 10 new companies researched per week (30 min, mostly automated enrichment).
