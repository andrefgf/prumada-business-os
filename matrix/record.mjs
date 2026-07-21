// record.mjs — write one test result into data/results.csv, then you rebuild.
// The runner will call recordResult() directly; the CLI is for filling cells by hand.
//
//   node record.mjs --dapp Aave --wallet MetaMask --flow connect \
//        --result pass --evidence evidence/aave-mm-connect.mp4 --notes "…"
//
// Pure Node, no deps. Keeps the CSV the single source of truth; build.mjs renders it.
import { readFileSync, writeFileSync } from 'node:fs'

const FILE = new URL('./data/results.csv', import.meta.url)
const KEYS = ['dapp', 'dapp_url', 'wallet', 'wallet_version', 'chain', 'flow', 'result',
  'evidence_url', 'notes', 'tested_at', 'harness_version', 'disclosed_at', 'vendor_response']
const HARNESS_VERSION = '0.1.0'
const VALID = new Set(['pass', 'fail', 'blocked', 'pending', 'n/a'])

function parseCSV(text) {
  const rows = []; let row = [], f = '', q = false
  for (let i = 0; i < text.length; i++) {
    const c = text[i]
    if (q) { if (c === '"' && text[i + 1] === '"') { f += '"'; i++ } else if (c === '"') q = false; else f += c }
    else if (c === '"') q = true
    else if (c === ',') { row.push(f); f = '' }
    else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; if (f !== '' || row.length) { row.push(f); rows.push(row); row = []; f = '' } }
    else f += c
  }
  if (f !== '' || row.length) { row.push(f); rows.push(row) }
  const head = rows.shift()
  return rows.map(r => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ''])))
}
const cell = v => /[",\n]/.test(v ?? '') ? `"${String(v).replace(/"/g, '""')}"` : (v ?? '')
const toCSV = rows => [KEYS.join(','), ...rows.map(r => KEYS.map(k => cell(r[k])).join(','))].join('\n') + '\n'

// Update the row matching (dapp, wallet, flow). Returns the updated row or throws if no such cell.
export function recordResult({ dapp, wallet, flow, result, evidence_url = '', notes = '', chain, disclosed_at, vendor_response }) {
  if (!VALID.has(result)) throw new Error(`result must be one of ${[...VALID].join(', ')} — got "${result}"`)
  if (result === 'fail' && !evidence_url) throw new Error('a fail needs evidence_url — no unverified failures in a public matrix')
  const rows = parseCSV(readFileSync(FILE, 'utf8'))
  const r = rows.find(x => x.dapp === dapp && x.wallet === wallet && x.flow === flow)
  if (!r) throw new Error(`no cell for ${dapp} / ${wallet} / ${flow} — is it in the seed grid?`)
  Object.assign(r, {
    result, evidence_url, notes,
    tested_at: new Date().toISOString().slice(0, 10),
    harness_version: HARNESS_VERSION,
    ...(chain ? { chain } : {}),
    ...(disclosed_at ? { disclosed_at } : {}),
    ...(vendor_response ? { vendor_response } : {}),
  })
  writeFileSync(FILE, toCSV(rows))
  return r
}

// --- CLI ---
if (import.meta.url === `file://${process.argv[1]}`) {
  const a = {}; const A = process.argv.slice(2)
  for (let i = 0; i < A.length; i += 2) a[A[i].replace(/^--/, '')] = A[i + 1]
  if (a.evidence && !a.evidence_url) a.evidence_url = a.evidence   // --evidence is a friendly alias
  try {
    const r = recordResult(a)
    console.log(`recorded: ${r.dapp} / ${r.wallet} / ${r.flow} → ${r.result}`)
    console.log('now run: node build.mjs')
  } catch (e) { console.error('✗', e.message); process.exit(1) }
}
