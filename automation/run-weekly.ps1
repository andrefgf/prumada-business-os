# Prumada — weekly signal crawl
#
# Runs on André's machine, NOT in the Cowork sandbox. The sandbox's egress proxy
# blocks api.github.com outright (verified 2026-08-05: HTTP 000 / "Tunnel
# connection failed: 403 Forbidden"), so no token can fix it there. The crawl
# belongs here; the Sunday Claude task does the verification half, which is the
# part that needs judgement.
#
# Requires GITHUB_TOKEN in the environment. Without it the API allows 60 requests
# an hour and the run dies around the ninth org. A CLASSIC TOKEN WITH NO SCOPES is
# enough — it reads only public data and lifts the limit to 5,000/h. Do not grant
# scopes it does not need.
#
# Scheduled: Sundays 18:00, an hour before the Claude verification task at 19:00.

$ErrorActionPreference = 'Continue'
$root = 'C:\Users\Andre\prumada-business-os\automation'
$log  = Join-Path $root 'output\weekly-run.log'

Set-Location $root
New-Item -ItemType Directory -Force -Path (Join-Path $root 'output') | Out-Null

"=== $(Get-Date -Format 'yyyy-MM-dd HH:mm') ===" | Out-File -Append $log

if (-not $env:GITHUB_TOKEN) {
    "  WARNING: GITHUB_TOKEN not set - will rate-limit after ~9 orgs" | Tee-Object -Append $log
}

foreach ($script in 'github-monitor/monitor.py',
                    'funding-monitor/monitor.py',
                    'lead-scorer/score.py',
                    'dashboard/build.py') {
    "--- $script" | Out-File -Append $log
    python $script 2>&1 | Tee-Object -Append $log
}

# The dashboard regenerates last, so the view can never be older than the data.
# It is NOT committed - output/ is gitignored and it carries names and scores.
"=== done ===" | Out-File -Append $log
"open: $root\output\dashboard.html" | Tee-Object -Append $log
