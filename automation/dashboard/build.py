#!/usr/bin/env python3
"""Pipeline dashboard — one page showing the whole funnel.

Reads crm/companies.csv, crm/pipeline.csv and automation/output/signals.csv and
writes automation/output/dashboard.html. Zero dependencies; open the file in a
browser, it needs nothing.

WHY THIS EXISTS
State currently lives in three CSVs plus private/NOW.md, and no view shows where a
company actually IS. The funnel has eight stages and the two numbers that decide
whether a week worked — named buyers, and outstanding asks — are not visible
anywhere without reading a file by hand.

PRIVACY: output lands in automation/output/, which is gitignored. It contains
names, scores and pipeline state. Never move it anywhere tracked.

Usage:  python dashboard/build.py
"""
import csv
import html
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "automation" / "output" / "dashboard.html"
TODAY = date.today()


def read(p: Path) -> list[dict]:
    if not p.exists():
        return []
    with p.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def days_until(s: str) -> int | None:
    try:
        return (datetime.strptime(s.strip(), "%Y-%m-%d").date() - TODAY).days
    except Exception:
        return None


def verdict_of(c: dict) -> str:
    """yes / likely / no / unverified — the field that keeps biting.

    The column is free text, so read the leading token only. "likely" is a GUESS,
    not a verdict: it is kept separate from "yes" on purpose. Anything that is not
    an explicit yes/likely/no is unverified, including blank.
    """
    v = (c.get("signal_is_wallet_layer") or "").strip().lower()
    if v.startswith("yes"):
        return "yes"
    if v.startswith("likely"):
        return "likely"
    if v.startswith("no"):
        return "no"
    return "unverified"


# Exact map, never a prefix guess. "1-signal" is a row that exists but has had
# nothing sent — it is NOT a draft, and reading it as one inflates the funnel.
STAGE_MAP = {
    "0-drafted":     "drafted",
    "1-signal":      "researched",
    "1-invite-sent": "contacted",
    "2-contacted":   "contacted",
    "3-connected":   "engaged",
    "3-engaged":     "engaged",
    "4-proposal":    "ask",
    "5-won":         "won",
}


def classify(comp: dict | None, pipe: dict | None) -> str:
    """Which funnel stage. Pipeline state always wins over research state."""
    if pipe:
        if (pipe.get("outcome") or "").lower().startswith(
                ("parked", "declined", "lost", "no-reply")):
            return "closed"
        # An ask is a FIELD, not an inference. The previous version substring-matched
        # "ask" in next_step and counted a recruiter who "asked for a CV" as an
        # outstanding commercial ask. Only an explicit date counts.
        if (pipe.get("ask_sent_date") or "").strip():
            return "ask"
        return STAGE_MAP.get((pipe.get("stage") or "").strip(), "contacted")
    if not comp:
        return "untouched"
    v = verdict_of(comp)
    if v == "yes":
        return "target"          # verified wallet-layer, never contacted
    if v == "no":
        return "ruled-out"
    return "unverified" if (comp.get("last_signal") or "").strip() else "untouched"


STAGES = [
    ("untouched",  "Untouched",          "no signal yet"),
    ("unverified", "Signal, unverified", "needs a diff opened"),
    ("ruled-out",  "Ruled out",          "signal was not wallet-layer"),
    ("target",     "VERIFIED TARGET",    "wallet-layer, never contacted"),
    ("researched", "In CRM, unsent",     "row exists, nothing sent"),
    ("drafted",    "Drafted",            "written, not sent"),
    ("contacted",  "Contacted",          "sent, awaiting them"),
    ("engaged",    "Engaged",            "replying"),
    ("ask",        "ASK OUTSTANDING",    "a priced ask is live"),
    ("won",        "BUYER",              "signed"),
    ("closed",     "Closed",             "parked or declined"),
]


def main() -> None:
    companies = {c["company"]: c for c in read(ROOT / "crm" / "companies.csv")}
    pipeline = {p["company"]: p for p in read(ROOT / "crm" / "pipeline.csv")}
    signals = read(ROOT / "automation" / "output" / "signals.csv")

    names = set(companies) | set(pipeline)
    rows = []
    for name in names:
        comp, pipe = companies.get(name), pipeline.get(name)
        stage = classify(comp, pipe)
        d = days_until(pipe.get("next_step_date", "")) if pipe else None
        rows.append({
            "company": name,
            "stage": stage,
            "score": int((comp or {}).get("total_score") or 0),
            "segment": (comp or {}).get("segment", ""),
            "verdict": verdict_of(comp) if comp else "unverified",
            "awaiting": (pipe or {}).get("awaiting", ""),
            "contact": (pipe or {}).get("contact", "")[:60],
            "due": (pipe or {}).get("next_step_date", ""),
            "days": d,
            "signal": ((comp or {}).get("last_signal") or "")[:70],
            "url": (comp or {}).get("last_signal_url", ""),
            "next": ((pipe or {}).get("next_step") or "")[:110],
        })

    by_stage = {k: [r for r in rows if r["stage"] == k] for k, _, _ in STAGES}
    n_ask = len(by_stage["ask"])
    n_target = len(by_stage["target"])
    n_won = len(by_stage["won"])
    # "ball in my court" = anything needing André, excluding closed
    mine = [r for r in rows if r["awaiting"] == "me" and r["stage"] != "closed"]
    overdue = [r for r in rows if r["days"] is not None and r["days"] < 0
               and r["stage"] not in ("closed",)]
    unverified_hot = sorted(
        [r for r in by_stage["unverified"] if r["score"] >= 60],
        key=lambda r: -r["score"])

    def esc(s):
        return html.escape(str(s or ""))

    def table(rs, cols=("company", "score", "verdict", "awaiting", "due", "next")):
        if not rs:
            return '<p class="none">nothing here</p>'
        head = "".join(f"<th>{c}</th>" for c in cols)
        body = ""
        for r in rs:
            tds = ""
            for c in cols:
                v = r[c]
                cls = ""
                if c == "verdict":
                    cls = f' class="v-{v}"'
                if c == "due" and r["days"] is not None and r["days"] < 0:
                    v = f"{v} ({abs(r['days'])}d late)"
                    cls = ' class="late"'
                if c == "company" and r["url"]:
                    v = f'<a href="{esc(r["url"])}" target="_blank">{esc(v)}</a>'
                    tds += f"<td>{v}</td>"
                    continue
                tds += f"<td{cls}>{esc(v)}</td>"
            body += f"<tr>{tds}</tr>"
        return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'

    funnel = ""
    for key, label, note in STAGES:
        rs = sorted(by_stage[key], key=lambda r: -r["score"])
        hot = " hot" if key in ("target", "ask") else ""
        funnel += (
            f'<div class="stage{hot}"><div class="n">{len(rs)}</div>'
            f'<div class="lbl">{label}</div><div class="note">{note}</div>'
            f'<div class="who">{", ".join(esc(r["company"]) for r in rs[:8])}'
            f'{" …" if len(rs) > 8 else ""}</div></div>')

    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prumada pipeline — {TODAY}</title><style>
:root{{--bg:#16171a;--fg:#e8e6e3;--mut:#8b8b85;--line:#2c2e33;--card:#1c1e22;
--go:#3fb950;--warn:#d29922;--bad:#f85149;--hot:#58a6ff}}
*{{box-sizing:border-box}}body{{font:14px/1.5 ui-sans-serif,system-ui,sans-serif;
background:var(--bg);color:var(--fg);margin:0;padding:28px;max-width:1200px;margin:0 auto}}
h1{{font-size:19px;margin:0 0 2px}}h2{{font-size:13px;text-transform:uppercase;
letter-spacing:.06em;color:var(--mut);margin:30px 0 10px;font-weight:600}}
.sub{{color:var(--mut);font-size:12px;margin-bottom:22px}}
.big{{display:flex;gap:14px;margin-bottom:26px;flex-wrap:wrap}}
.kpi{{background:var(--card);border:1px solid var(--line);border-radius:9px;
padding:14px 20px;min-width:150px}}
.kpi .v{{font-size:30px;font-weight:700;line-height:1}}
.kpi .k{{font-size:11px;text-transform:uppercase;letter-spacing:.05em;
color:var(--mut);margin-top:5px}}
.kpi.goal .v{{color:var(--hot)}}
.funnel{{display:flex;gap:7px;overflow-x:auto;padding-bottom:6px}}
.stage{{background:var(--card);border:1px solid var(--line);border-radius:8px;
padding:11px 13px;min-width:132px;flex:1}}
.stage.hot{{border-color:var(--hot)}}
.stage .n{{font-size:23px;font-weight:700}}
.stage .lbl{{font-size:11px;font-weight:600;margin-top:3px}}
.stage .note{{font-size:10px;color:var(--mut);margin-top:2px}}
.stage .who{{font-size:10px;color:var(--mut);margin-top:7px;line-height:1.45;
border-top:1px solid var(--line);padding-top:6px;min-height:30px}}
table{{width:100%;border-collapse:collapse;font-size:12.5px}}
th{{text-align:left;font-size:10px;text-transform:uppercase;letter-spacing:.05em;
color:var(--mut);padding:6px 9px;border-bottom:1px solid var(--line)}}
td{{padding:7px 9px;border-bottom:1px solid var(--line);vertical-align:top}}
td a{{color:var(--hot);text-decoration:none}}td a:hover{{text-decoration:underline}}
.v-yes{{color:var(--go);font-weight:600}}.v-no{{color:var(--mut)}}
.v-likely{{color:var(--warn);opacity:.85}}
.v-unverified{{color:var(--warn)}}.late{{color:var(--bad);font-weight:600}}
.none{{color:var(--mut);font-size:12px;font-style:italic}}
.warn{{background:#2a2113;border:1px solid var(--warn);border-radius:8px;
padding:12px 15px;margin:22px 0;font-size:12.5px}}
</style></head><body>

<h1>Prumada pipeline</h1>
<div class="sub">{TODAY} · {len(companies)} researched · {len(pipeline)} in pipeline ·
{len(signals)} signals on file · regenerated by <code>dashboard/build.py</code></div>

<div class="big">
  <div class="kpi goal"><div class="v">{n_won}</div><div class="k">named buyers</div></div>
  <div class="kpi goal"><div class="v">{n_ask}</div><div class="k">asks outstanding</div></div>
  <div class="kpi"><div class="v">{n_target}</div><div class="k">verified targets</div></div>
  <div class="kpi"><div class="v">{len(mine)}</div><div class="k">ball in my court</div></div>
  <div class="kpi"><div class="v">{len(overdue)}</div><div class="k">overdue</div></div>
</div>

<h2>The funnel</h2>
<div class="funnel">{funnel}</div>

<div class="warn"><strong>Score is not relevance.</strong> On 2026-08-04 the
highest-scored signal on the board turned out to be an on-chain data SDK, and the
verification hit rate was 4 of 8. Nothing in <em>Signal, unverified</em> is a target
until Sunday's task opens the diff and writes a verdict.</div>

<h2>Asks outstanding — a price is sitting in front of these people</h2>
{table(sorted(by_stage['ask'], key=lambda r: r['company']),
       ("company", "contact", "awaiting", "due", "next"))}

<h2>Needs me now</h2>
{table(sorted(mine, key=lambda r: (r['days'] if r['days'] is not None else 999)),
       ("company", "contact", "due", "next"))}

<h2>Overdue</h2>
{table(sorted(overdue, key=lambda r: r['days'] or 0), ("company", "awaiting", "due", "next"))}

<h2>Verified targets — wallet-layer, never contacted</h2>
{table(sorted(by_stage['target'], key=lambda r: -r['score']),
       ("company", "score", "segment", "signal"))}

<h2>Unverified but scoring high (&ge;60) — Sunday's queue</h2>
{table(unverified_hot, ("company", "score", "segment", "signal"))}

<h2>Waiting on them</h2>
{table(sorted([r for r in rows if r['awaiting'] == 'them' and r['stage'] != 'closed'],
              key=lambda r: (r['days'] if r['days'] is not None else 999)),
       ("company", "contact", "due", "next"))}

</body></html>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc, encoding="utf-8")
    print(f"dashboard -> {OUT}")
    print(f"  {n_ask} asks outstanding · {n_target} verified targets · "
          f"{len(mine)} need you · {len(overdue)} overdue")
    print(f"  {len(unverified_hot)} unverified signals scoring 60+ queued for Sunday")


if __name__ == "__main__":
    sys.exit(main())
