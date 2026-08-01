// Wallet Compatibility Matrix — static site generator.
// Reads data/*.csv, writes index.html with everything inlined. No dependencies,
// no framework, no runtime fetch — the output opens from disk or any static host.
//   node build.mjs
import { readFileSync, writeFileSync } from 'node:fs'

// --- minimal quote-aware CSV parser -------------------------------------
function parseCSV(text) {
  const rows = []
  let row = [], field = '', q = false
  for (let i = 0; i < text.length; i++) {
    const c = text[i]
    if (q) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++ }
      else if (c === '"') q = false
      else field += c
    } else if (c === '"') q = true
    else if (c === ',') { row.push(field); field = '' }
    else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[i + 1] === '\n') i++
      if (field !== '' || row.length) { row.push(field); rows.push(row); row = []; field = '' }
    } else field += c
  }
  if (field !== '' || row.length) { row.push(field); rows.push(row) }
  const head = rows.shift()
  return rows.map(r => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ''])))
}

const esc = s => String(s ?? '').replace(/[&<>]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[m]))
const results = parseCSV(readFileSync('data/results.csv', 'utf8'))
const wallets = parseCSV(readFileSync('data/wallets.csv', 'utf8'))

const WALLETS = ['MetaMask', 'Rabby', 'OneKey', 'Phantom']
const FLOWS = ['connect', 'sign', 'reconnect', 'reject']
const dapps = [...new Map(results.map(r => [r.dapp, r.dapp_url])).entries()]

const counts = results.reduce((a, r) => (a[r.result] = (a[r.result] || 0) + 1, a), {})
const cell = (dapp, wallet, flow) =>
  results.find(r => r.dapp === dapp && r.wallet === wallet && r.flow === flow) || { result: 'n/a' }

const badge = r => {
  const map = { pass: 'pass', fail: 'fail', blocked: 'blk', pending: 'pend', 'n/a': 'na' }
  const label = { pass: '✓', fail: '✕', blocked: '‖', pending: '·', 'n/a': '' }

  // The tooltip carries enough to judge the cell without leaving the page:
  // the verdict, WHICH chain and WHEN it was measured, then the note.
  const meta = [r.chain, r.tested_at].filter(Boolean).join(' · ')
  const title = [esc(r.result), meta && esc(meta), r.notes && esc(r.notes)]
    .filter(Boolean)
    .join(' — ')
  const span = `<span class="b ${map[r.result] || 'na'}" title="${title}">${label[r.result] ?? '·'}</span>`

  // A cell nobody can verify is just an opinion in a table. Every measured cell
  // links out to the CI run that produced it, so a vendor who disputes a result
  // can go straight to the evidence rather than taking our word for it. This is
  // the whole reason the matrix is worth publishing at all.
  return r.evidence_url
    ? `<a class="ev" href="${esc(r.evidence_url)}" target="_blank" rel="noopener noreferrer">${span}</a>`
    : span
}

const grids = dapps.map(([dapp, url]) => `
  <h3>${esc(dapp)} <a href="https://${esc(url)}" class="src">${esc(url)}</a></h3>
  <table class="grid">
    <thead><tr><th>flow</th>${WALLETS.map(w => `<th>${w}</th>`).join('')}</tr></thead>
    <tbody>${FLOWS.map(fl => `<tr><td class="flow">${fl}</td>${WALLETS.map(w => `<td>${badge(cell(dapp, w, fl))}</td>`).join('')}</tr>`).join('')}</tbody>
  </table>`).join('')

const walletTable = `
  <table class="ident">
    <thead><tr><th>wallet</th><th>EIP-6963 rdns</th><th>window.ethereum flag</th><th>announced</th></tr></thead>
    <tbody>${wallets.map(w => `<tr>
      <td>${esc(w.wallet)}</td><td class="mono">${esc(w.rdns_eip6963)}</td>
      <td class="mono">${esc(w.legacy_window_ethereum_flag)}</td><td>${esc(w.announced)}</td></tr>`).join('')}</tbody>
  </table>`

const REPO = 'https://github.com/andrefgf/prumada-business-os/blob/main/matrix'

const html = `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wallet Compatibility Matrix — Prumada</title>
<style>
  :root{--bg:#fff;--fg:#1a1a1a;--mut:#666;--line:#e5e5e5;--pass:#1a7f37;--fail:#cf222e;--blk:#9a6700;--pend:#8c959f;--card:#fafafa}
  *{box-sizing:border-box}body{font:15px/1.5 -apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg);margin:0;padding:32px;max-width:900px;margin:0 auto}
  h1{font-size:24px;margin:0 0 4px}h2{font-size:15px;font-weight:600;margin:32px 0 8px;padding-top:16px;border-top:1px solid var(--line)}
  h3{font-size:15px;margin:20px 0 6px}.src{font-weight:400;font-size:12px;color:var(--mut);margin-left:8px}
  .lede{color:var(--mut);margin:0 0 8px}.mono{font-family:ui-monospace,Menlo,monospace;font-size:12px}
  table{border-collapse:collapse;width:100%;margin:4px 0}th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line)}
  th{font-size:12px;text-transform:uppercase;letter-spacing:.03em;color:var(--mut);font-weight:600}
  .grid td{text-align:center}.grid .flow{text-align:left;color:var(--mut)}
  .b{display:inline-block;min-width:20px;font-weight:700}.b.pass{color:var(--pass)}.b.fail{color:var(--fail)}.b.blk{color:var(--blk)}.b.pend{color:var(--pend)}
  .ev{text-decoration:none;border-bottom:1px dotted var(--mut)}.ev:hover{border-bottom-style:solid}
  .legend{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--mut);margin:8px 0}
  .count{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:10px 14px;display:inline-block;font-size:13px}
  footer{margin-top:40px;padding-top:16px;border-top:1px solid var(--line);color:var(--mut);font-size:12px}
</style></head><body>
<h1>Wallet Compatibility Matrix</h1>
<p class="lede">Which wallets actually work with which dApps — tested with real wallets, no mocks. Every measured cell links to the CI run that produced it, and hovering a cell shows the chain, the date and what was asserted. Vendors get right of reply before publication.</p>
<p class="count"><strong>${results.length}</strong> cells planned · ${counts.pass || 0} pass · ${counts.fail || 0} fail · ${counts.pending || 0} pending · <strong>not yet published</strong></p>
<p class="lede"><a href="${REPO}/METHODOLOGY.md">How a cell is measured</a> · <a href="${REPO}/flows.md">What each flow asserts</a> · <a href="${REPO}/DISCLOSURE.md">Right of reply &amp; disclosure log</a></p>

<h2>Wallet identity reference &nbsp;<span class="lede" style="font-weight:400">— verified 2026-07-26, five extensions installed together</span></h2>
<p class="lede">All five announce synchronously over EIP-6963, each with a distinct, honest <span class="mono">rdns</span>. The legacy <span class="mono">window.ethereum</span> slot tells a different story: on 2026-07-26 it reported <span class="mono">isMetaMask=true</span> <em>and</em> <span class="mono">isRabby=true</span> at once, with no <span class="mono">providers</span> array to disambiguate.</p>
<p class="lede"><strong>The same machine gave a different answer five days earlier.</strong> On 2026-07-21, before Rabby was installed, that slot reported <span class="mono">isMetaMask=true</span> and <span class="mono">isOneKey=true</span>. Nothing about the user changed — installing one more extension changed who owns the global. Two separate vendors have now been observed claiming to be MetaMask there. A dApp that detects wallets via <span class="mono">window.ethereum.isMetaMask</span> is reading a value that depends on install order, not on the user's choice; only <span class="mono">rdns</span> is trustworthy.</p>
${walletTable}

<h2>The grid</h2>
<p class="lede"><strong>A <span class="mono">fail</span> records an observation, not a diagnosis.</strong> It says a documented assertion did not hold for one dApp + wallet + flow on one date — it does not name a responsible layer. When a flow fails, the wallet, the dApp's connector, and provider identity itself are all live explanations, and telling them apart takes a separate experiment. Cells are published on the observation's evidence; blame is published on the diagnosis's evidence, never on the observation's. See <a href="${REPO}/METHODOLOGY.md#4-measurement-precedes-attribution">§4</a>.</p>
<div class="legend"><span>✓ pass</span><span>✕ fail</span><span>‖ blocked</span><span>· pending</span></div>
${grids}

<footer>
  Generated by <span class="mono">matrix/build.mjs</span> from <span class="mono">data/results.csv</span>. Rebuild after every test run.<br>
  dApps chosen for connector-stack diversity, not for any commercial relationship. Rejection is a first-class flow: it's where mocked providers diverge most from real ones, and where users lose gas.
</footer>
</body></html>`

writeFileSync('index.html', html)
console.log(`index.html written — ${results.length} cells across ${dapps.length} dApps, ${wallets.length} wallets profiled`)
