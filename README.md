# Prumada — Business Operating System

**Prumada** is a specialized Web3 QA company: end-to-end testing of wallet-driven flows for dApps, DeFi protocols, and wallet infrastructure providers. No mocks — real wallets, real transactions, real on-chain assertions.

> *Prumada* (Portuguese): a plumb line — the tool that proves something is true and vertical. That's the brand: we verify that what you shipped actually works.

**Proof of work:** [defi-wallet-e2e](https://github.com/andrefgf/defi-wallet-e2e) — E2E tests driving a real MetaMask against live Aave v3, green in CI.

**Founder:** André Guerra ([LinkedIn](https://www.linkedin.com/in/andrefgfrancisco)) — QA automation engineer. Solo, EU-based, serving global clients.

---

## What this repository is

This is not documentation — it's the operating manual for the business. Every doc translates into weekly actions. Every CSV is a live database. Every script in `automation/` is a tool that replaces a paid sales product.

```
prumada-business-os/
├── docs/            # Strategy: ICP → positioning → GTM → pricing → playbook → KPIs → financial model
├── crm/             # companies.csv (target database), leads.csv, pipeline.csv
├── outreach/        # LinkedIn / email / follow-up templates, proposal template, call scripts
├── content/         # LinkedIn posts, blog articles, video scripts
├── automation/      # Python tools: GitHub monitor, funding monitor, lead scorer, outreach drafter
└── scripts/         # Utility scripts
```

## Where to start

| If you want to… | Go to |
|---|---|
| Understand who we sell to | `docs/01_ICP.md` |
| See the pitch in one sentence | `docs/02_Positioning.md` |
| Know what to do this week | `docs/03_GTM.md` (§ Weekly cadence) |
| See what we sell and for how much | `docs/04_Services.md` + `private/05_Pricing.md` (local only) |
| Run a sales conversation | `docs/06_Sales_Playbook.md` + `outreach/` |
| Find who to contact today | `crm/companies.csv` + `automation/lead-scorer/` |
| Check if the business is working | `docs/12_KPIs.md` + `private/14_Financial_Model.md` (local only) |

## Operating rhythm (solo founder, ~10 focused hrs/week)

- **Monday (1h):** run `automation/` tools → review top-scored leads → pick 10 outreach targets.
- **Tue–Thu (30 min/day):** send 3–5 personalized touches/day, log in `crm/pipeline.csv`.
- **Friday (1h):** publish 1 LinkedIn post (from `content/`), update KPIs, review pipeline.
- **Weekend blocks:** delivery work, open-source, blog article every 2 weeks.

## Ground rules

1. **Build in public.** The framework is open; pricing, financials, client names, and pipeline data stay local-only (`private/` and `crm/leads|pipeline` are gitignored — back them up outside GitHub).
2. **Signal-based outreach only.** Never contact a company without a concrete buying signal (see `docs/11_Lead_Scoring.md`).
3. **Productized > bespoke.** Sell the packages in `docs/04_Services.md`; custom work only above the day-rate floor.
4. **Everything feeds the flywheel:** delivery → learnings → content → inbound → delivery.
