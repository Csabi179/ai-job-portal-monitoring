# MatchWise — AI Job Portal Monitoring

Monitoring for the university AI-assisted job portal, using an Oracle Ubuntu
ARM64 VM, Render backend, Vercel frontend and Supabase. Reviewed December 1, 2026.

## Current status

The existing frontend-request-correlation branch is consolidated into `main`.
The merge tree is identical to `06d6682`; no new runtime code was written for
the merge. The presentation-preparation follow-up is documentation, diagrams
and historical test data only. **No Oracle deployment/restart or frontend/backend
release is required because of this repository consolidation.** See
[deployment status and evidence boundaries](docs/DEPLOYMENT_STATUS.md).

## Main dashboard

The English **MatchWise | Unified Monitoring** UID is
`matchwise-unified-overview-en`; its Hungarian counterpart keeps
`matchwise-unified-overview` and a visible `HU` suffix. Both have service-grouped
views of frontend/backend availability, database/Oracle resources, HTTP activity
and pipeline health. The source models are in
`grafana/provisioning/dashboards/json`; row elements are included in panel counts.

## Service comparison and security signals

English **MatchWise · Service Comparison** uses `matchwise-service-comparison-en`.
It compares services with shared units and distinguishes unavailable measurements
from zero. The existing operational Average/P95 graph summarizes independent
frontend/backend populations; the sample-count chart explains their observations.
The added matched-request chart joins IDs and plots both durations at the browser
request start. Its table includes method, route, statuses, backend code and ID.
Click a point's Request ID link to filter the same dashboard/table.

Frontend fetch time ends at response headers; backend duration is server
processing, so their difference is not pure network time. The request-detail
view is bounded to 64 details/browser batch and 1000 log lines/query side.
See [Service Comparison](docs/SERVICE_COMPARISON_DASHBOARD.en.md) and
[request correlation](docs/REQUEST_CORRELATION.md).

## Stack and ingestion

- Oracle Docker Compose: six base services—Prometheus, Grafana, Node Exporter,
  Blackbox Exporter, Loki and Alloy—plus Caddy in the deployed `public` profile.
- Render logs: Pino → Render Logs API → Python/systemd collector → deduplicated
  JSONL → Alloy → Loki. Original Render event timestamps are retained.
- Render resources: Metrics API → Python/systemd collector → textfile → Node
  Exporter → Prometheus.
- Browser: 60-second reports → public Caddy telemetry path → local Python receiver;
  aggregates go to Prometheus and bounded request details to JSONL/Alloy/Loki.
- Supabase Metrics API and host/probe metrics → Prometheus → Grafana.
- Alerting: **16 permanent English rules**, delivering firing/resolved events to
  the team's Telegram group. Evidence is recorded per test, not claimed for every
  rule. Full VM failure cannot reliably be reported by the same VM.

Backend/frontend probes and normal scrapes are every 60 seconds in the committed
configuration. Samples are not continuous-uptime guarantees. Prometheus retains
7 days or 2 GB; JSONL rotation is 20 MB with seven archives. Loki retention is
separate. No Vercel host CPU/RAM or browser Web Vitals are collected.

## Installation and operations

Start with the [architecture and operations guide](docs/MONITORING_GUIDE.md),
[complete English-first documentation index](docs/README.md) and
[English architecture diagram](docs/architecture/README.en.md).
Hungarian originals remain; every Hungarian guide has an English counterpart
or a shared English section. Historical intermediate rollout commands are not
new post-merge installation tasks.

Local checks, without a production deployment:

```bash
python3 scripts/check-service-dashboards.py grafana/provisioning/dashboards/json
python3 scripts/check-request-correlation-dashboard.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

The historical final-audit fixtures are unmodified old Git blobs outside Grafana
provisioning. Their [provenance](docs/testing/HISTORICAL_DASHBOARD_FIXTURES.md)
explains why they must never replace current dashboards. Use an LF-preserving
checkout for byte-equality generator tests.

## Backend migration

The existing Render backend was switched to the team's main branch with its
service URL/ID retained. A future backend/project change must review HTTP targets,
collector identifiers and private settings separately. The monitoring history
merge does not redeploy either application repository.

## Security and limits

Only Caddy publishes the normal web access path; internal monitoring endpoints
bind to loopback. Browser reports are untrusted; CORS is not authentication.
Both `https://matchwise.tech` and `https://www.matchwise.tech` are explicit
production origins. Keys, .env, private state, user logs and CV data stay out of Git.

The operator previously applied runtime files individually; its checkout HEAD
must not be treated as the deployed version of every file. Do not reset/pull or
replay old installers merely to align Git history. Project shutdown target remains
no later than December 15, 2026.

## HTTPS team access

Team access is through https://grafana-r0cecq.duckdns.org/ with Grafana login.
The recorded shared Viewer setup allowed Unified only; Comparison access must be
verified for the actual demo account. Users/ACLs live in Grafana's database, not
dashboard JSON. Dashboard visibility does not provide datasource-level isolation.
See the [English HTTPS guide](docs/GRAFANA_HTTPS_ACCESS.en.md).

## CV and AI preparation

HTTP logs can show complete endpoint duration/status, including profile/AI routes.
They do not provide internal AI spans, tokens, cost or provider-specific metrics.
Earlier Cloudinary/Cloudflare source observations are dated evidence, not a new
audit of deployed application internals. No importer, application deployment or
AI/database operation is executed by this presentation-preparation work.

## Verification

November 22–24 operator screenshots evidenced paired timings, request filtering
and production traffic. November 30 read-only checks returned frontend HTTP 200,
Grafana database `ok`, and accepted both production telemetry origins. They do
not replace an authenticated demo check of current data, Viewer permissions and
Telegram delivery. See [test evidence](docs/monitoring-tests.md).
