# 09 — SEO Strategy

## Thesis

This niche has near-zero search volume and near-100% buying intent. Someone searching "synpress headless not working in CI" is a frontend engineer mid-crisis — the Champion persona at maximum pain. Ranking for 30 such queries beats ranking for one generic "web3 testing services" term.

## Keyword clusters (pain-first)

### Cluster 1 — Tool-failure queries (highest intent, lowest competition)
- synpress not working / synpress headless / synpress metamask version
- metamask e2e testing playwright
- playwright metamask extension headless
- metamask popup not appearing playwright/puppeteer
- dapp e2e testing CI
- test metamask transaction automatically

### Cluster 2 — How-to queries
- how to test wallet connection flow
- e2e test dapp with real wallet
- playwright chrome extension testing
- test erc20 approve flow
- on-chain assertions testing viem

### Cluster 3 — Service/commercial queries (lower volume, direct revenue)
- web3 qa services / dapp testing services / wallet testing company
- hire web3 qa engineer / web3 test automation consultant

### Cluster 4 — Brand-adjacent
- defi-wallet-e2e, prumada testing

## Architecture

- **Site:** prumada.io (or .dev) — check availability. Simple static site: home (positioning + proof), services (3 packages), writing (the blog), about.
- **One fortress article per cluster-1 query**, each answering the query *completely* (code included). The complete-answer strategy: engineers share what solved their problem.
- Blog posts cross-published to dev.to/Hashnode with canonical → domain authority while the site is new.
- The GitHub repo README is itself a search asset — it already ranks for tool-failure phrases; keep enriching it and link it to the site both ways.

## Technical checklist

- [ ] Buy domain, set up static site (Astro/Hugo — fast, boring, fine)
- [ ] OG images per article (Playwright screenshot of the trace viewer = perfect OG image)
- [ ] Schema.org `ProfessionalService` + article markup
- [ ] Search Console from day 1; watch which failure-mode queries arrive and write the missing ones
- [ ] Each fortress article links to the matching service package (audit for incidents, build for greenfield)

## What we don't do

- No keyword-stuffed service pages, no AI-listicle content, no link buying. The audience is engineers with the best BS detectors on earth; one hollow page burns the brand that the repo's honesty built.

## KPI (see 12_KPIs.md)

Impressions and clicks on cluster-1 queries; inbound "found your article" mentions in discovery calls. Expect first meaningful traffic ~month 3–4 after the fortress article ships.
