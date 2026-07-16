# Automation — the sales stack we build instead of buy

Four tools, one pipeline, zero SaaS subscriptions:

```
github-monitor ──┐
                 ├──▶ signals.csv ──▶ lead-scorer ──▶ top-20 list ──▶ ai-outreach ──▶ drafts/
funding-monitor ─┘         ▲
                 (manual signals too)
```

| Tool | What it does | Cadence |
|---|---|---|
| `github-monitor/` | Watches every `github_org` in the CRM for recent activity + wallet-related dependency changes (wagmi, viem, walletconnect, metamask…) | Monday |
| `funding-monitor/` | Scans crypto-news RSS feeds for funding announcements matching CRM companies (and finds new companies to add) | Monday |
| `lead-scorer/` | Applies the model in `docs/11_Lead_Scoring.md`: fit score from CRM fields + decayed signal score from `signals.csv` → writes scores back + prints the top-20 | Monday |
| `ai-outreach/` | Drafts personalized touches from a lead's signal + templates in `outreach/` (offline template mode, or Claude API mode with `ANTHROPIC_API_KEY`) | As needed |

## Setup

```bash
cd automation
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export GITHUB_TOKEN=ghp_...        # optional but strongly recommended (rate limits)
export ANTHROPIC_API_KEY=sk-...    # optional, only for ai-outreach --ai
```

## Monday routine (~15 min)

```bash
python github-monitor/monitor.py            # writes/updates output/signals.csv
python funding-monitor/monitor.py           # appends funding signals
python lead-scorer/score.py                 # scores CRM, prints top-20
python ai-outreach/draft.py --company "Openfort" --channel linkedin
```

All generated data lands in `automation/output/` (gitignored). Manual signals (things you saw on X, at a meetup, in a changelog) go in `output/signals.csv` by hand — same format, the scorer treats them identically.
