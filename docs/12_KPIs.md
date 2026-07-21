# 12 — KPIs

One page, updated every Friday. If a number can't be filled in 5 minutes from `crm/` + calendars, it's the wrong number.

## North star

**MRR-equivalent** = active retainers + (trailing-90-day project revenue ÷ 3).

## Weekly scorecard (the Friday ritual)

| Metric | Source | Target (steady state) |
|---|---|---|
| Signal-qualified companies identified | lead-scorer output | 20 |
| New sequences started | pipeline.csv | 10 |
| Touches sent (new + follow-up) | pipeline.csv | 15–25 |
| Replies | pipeline.csv | 3–5 |
| Discovery calls held | calendar | 1–2 |
| Proposals outstanding | pipeline.csv | 2–4 |
| Content published (posts + articles) | content/ | 1 + 0.5 |
| Delivery hours (if active client) | timesheet | ≤15 |

## Monthly scorecard

| Metric | Target M1–3 | Target M4–9 | Target M10+ |
|---|---|---|---|
| Audits sold | 1 | 1–2 | 1–2 |
| Builds sold | 0 | 0.5 | 1 |
| Active retainers | 0 | 1 | 2–3 |
| Revenue | see `private/14_Financial_Model.md` | — | — |
| Inbound leads | 0–1 | 2–4 | 5+ |
| GitHub stars (defi-wallet-e2e) | +20 | +50/mo | — |
| Newsletter/followers growth | baseline | +10%/mo | +10%/mo |

## Funnel conversion assumptions (v1 — replace with actuals after 8 weeks)

touch → reply 20% · reply → call 40% · call → proposal 60% · proposal → win 40% ⇒ ~52 touches per win. At 20 touches/week ≈ **1 win / 2.5 weeks**.

## Health checks (leading indicators of trouble)

- **Pipeline coverage:** open proposal value ≥ 2× next-quarter revenue target. Below → shift hours from delivery to outbound.
- **Signal freshness:** % of touches referencing a ≤14-day-old signal. Target 100%. Falling → automation needs tuning, or discipline slipped.
- **Delivery : sales hour ratio** worse than 2:1 while revenue < target → raise prices or reduce scope creep; do not add hours (side-project constraint is a feature: it forces pricing power).
- **Dormant resurrection rate:** % of dormant leads that re-engage on a new signal. If ~0, the breakup messages need work.

## Kill / double-down criteria (review at month 6)

- **Double-down** (consider going full-time): sustained monthly revenue above the threshold in `private/14_Financial_Model.md` for 2 consecutive months, ≥ 1 retainer, inbound ≥ 2/mo.
- **Persevere:** ≥ 2 paying clients, funnel conversions within 50% of assumptions.
- **Pivot the offer** (not the niche): audits sell but builds don't → productize harder; builds sell but audits don't → drop the audit price to a pure wedge (figure in `private/05_Pricing.md`).
- **Kill signals:** 200+ signal-based touches with <5% reply, or 10+ discovery calls with zero "we have this pain" confirmations.
