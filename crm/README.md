# CRM

Flat-file CRM. Good enough until ~30 simultaneous conversations; then consider a real tool.

## Files

- **companies.csv** — the target database (**gitignored — the target list and scores are competitive data and stay local**). Seeded July 2026 with 62 real companies across all four ICP segments. **Funding stage / employee counts are best-effort estimates — verify before citing them in outreach.** `fit_score`/`signal_score`/`total_score`/`band` are computed by `automation/lead-scorer/` — don't fill by hand.
- **companies.example.csv** — public schema template (what the repo shows on GitHub).
- **leads.csv** — individual people (gitignored — contains personal data, GDPR).
- **pipeline.csv** — one row per active deal/conversation (gitignored).

**Backup note:** everything gitignored has no backup by default — include `crm/*.csv` when you back up `private/`.

## Conventions

- `status`: new → watching → sequenced → conver