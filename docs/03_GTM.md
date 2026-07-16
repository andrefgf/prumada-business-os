# 03 — Go-To-Market Strategy

## Constraints (design around these, don't fight them)

- Solo founder, side project: **~10 focused hours/week** for sales+marketing, weekends for delivery.
- Zero brand, zero audience today. One strong open-source asset.
- EU timezone, global (mostly US/EU) clients — async-first sales motion.

## Strategy in one paragraph

Win the first customers with **signal-based outbound** (the automation tools make 10 hrs/week hit like 40), while **building in public** compounds into inbound. Every delivery produces content; every content piece cites the open-source proof; the open-source proof converts Champions who bring us to their Owner. Services fund the flywheel; tooling and productization scale it.

## The path to customer #1, #10, #100

### Customer 1 (weeks 1–8): warm + proof
- Post the defi-wallet-e2e writeup on LinkedIn, X, r/QualityAssurance, dev.to, Hacker News ("Show HN: E2E-testing a real MetaMask against live Aave — everything that broke").
- Direct outreach to 30 hand-picked companies where a **fresh buying signal** exists (wallet-related PRs, new chain launch, recent funding). Message references *their* repo activity, not our services.
- Offer customer #1 the **Pilot deal**: Wallet Flow Audit at 50% founding-client rate in exchange for a named case study.
- Parallel: 2–3 proposals into existing network (ex-colleagues, Portuguese tech scene, Web3 Lisbon community — Lisbon is a top-3 European crypto hub; use it).

### Customer 10 (months 3–9): repeatable outbound + first inbound
- Automation running weekly: GitHub monitor + funding monitor feeding lead scorer → top-20 list every Monday.
- 15–25 personalized touches/week. Expected funnel (cold, niche, signal-based): 25 touches → 5 replies → 2 calls → 0.5 deals/week.
- 1 LinkedIn post/week + 1 technical blog/2 weeks. Target: "wallet e2e testing", "synpress alternative", "metamask playwright" searches — low volume, 100% buying intent.
- First wallet-infra client (Segment B) becomes the referral engine.

### Customer 100 (year 2+): productize
- By customer ~15, patterns are obvious → package the suite as a **starter kit / SaaS** (hosted wallet-flow monitoring: "your critical flows, run against real wallets every night, alert on break").
- Services revenue funds it; open-source distribution markets it. See `13_Product_Roadmap.md`.

## Channels (ranked by expected ROI for this business)

1. **Signal-based cold outreach** (LinkedIn + email) — primary until inbound exists. See `07_Outbound.md`.
2. **Open-source / GitHub** — the repo is the storefront. Every issue answered in Synpress/Playwright communities is marketing.
3. **LinkedIn content** — buyers (eng leaders) live here. See `08_Content_Strategy.md`.
4. **SEO on pain keywords** — "synpress not working headless", "metamask e2e playwright". Tiny volume, perfect intent. See `09_SEO.md`.
5. **Ecosystem grants & partnerships** — Base/OP/Arbitrum grant programs; audit-firm referral partnerships. See `10_Partnerships.md`.
6. **Communities** — Web3 Lisbon, ETHGlobal hackathons (judge/mentor, don't compete), QA guilds, relevant Discords.

## Weekly execution cadence (the actual job)

| Day | Time | Action |
|---|---|---|
| Mon | 60 min | Run automation → review top-20 scored leads → pick 10 targets, draft touches with `ai-outreach` |
| Tue | 30 min | Send 5 touches (3 new + 2 follow-ups). Log in pipeline.csv |
| Wed | 30 min | Send 5 touches. Reply to all inbound within 24h |
| Thu | 30 min | Send 5 touches. 15 min engaging on target companies' LinkedIn posts |
| Fri | 60 min | Publish LinkedIn post. Update KPIs (`12_KPIs.md` metrics). Pipeline review: advance or kill every open item |
| Sat/Sun | delivery blocks | Client work; every 2nd week: blog article or open-source improvement |

## Rules

- **Never pitch without a signal.** If we can't name the PR, funding round, or release that makes them relevant *this week*, they're not a target this week.
- **Speed is the differentiator a solo can win on:** reply to inbound in hours, proposals in 48h, start dates in days not months.
- **Kill slow deals.** Two unanswered follow-ups → pipeline status `dormant`, recycle in 90 days.
