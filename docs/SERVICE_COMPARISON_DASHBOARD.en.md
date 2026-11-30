# Service Comparison dashboard

[Hungarian original/history](SERVICE_COMPARISON_DASHBOARD.md) · [Index](README.md) · [Status](SERVICE_COMPARISON_STATUS.en.md)

Updated December 1, 2026. This complete English counterpart covers the current
view and the later Hungarian evidence additions in the original shared guide.

## Identity and reading order

The English dashboard is **MatchWise · Service Comparison**, UID
`matchwise-service-comparison-en`. The Hungarian dashboard retains UID
`matchwise-service-comparison` and a visible `HU` suffix. Both have the same
measurements, layout and default filters; a language link preserves time context.

Read current checks/selected-period summaries first, then the three request views:

- **Response time trend — Average/P95:** interval summaries of independently
  observed frontend and backend populations. X uses Loki log time, not one
  shared request time. Delivery delay and differing observations can shift peaks.
- **Requests per interval:** sample counts for those same interval populations,
  not a claim that frontend and backend counts must always match.
- **Matched request timings:** an individual UUID join, retaining only pairs
  with both durations. Both values use browser request start time. No averaging;
  lines connect observations, not continuously measured latency.

The table below gives time, method, route, both durations/statuses, backend error
code and Request ID. The default order is slowest frontend duration first; clicking
Time allows ascending/descending order. Backend codes come from the matching
`http_request.errorCode` field; missing codes stay `—`, not success or a code
guessed from HTTP status. A point data link shows the full row UUID and filters
this same dashboard/table to it, retaining the time range; clear Request ID to return.

Continue with availability, load, errors, HTTP access/error signals and detailed
frontend diagnostics. Vercel host CPU/RAM are not collected, and their placeholder
cards were removed. The separately requested Backend Logs and generic Data
Sources/Measurement Guide sections remain absent from Comparison; independent
backend-log dashboards and Unified diagnostics remain available.

## Database/resource comparisons

Render resources use its Metrics API, independently of Pino request logs.
Supabase committed transactions describe project/database-wide activity, including
internal services and other clients. PostgREST waiting requests describe its
connection pool, not all PostgreSQL locks or waiting work. These are workload
context, not backend request counters or proof of a bottleneck.

An earlier 45-panel version placed database rates beside backend API rates/CPU
and backend P95 beside PostgREST queue with separate axes. Its preflight and
screenshots proved those specific queries rendered. The current service-grouped
overview prioritizes comparable units; any separate axes still require their
own units and must not be interpreted by curve intersection/height alone.

## Evidence and bounds

The November 18 SSH/Vite test showed repeated 60-second reports, auth/CV API
events, frontend histograms and backend/database context. Backend routes needed
relative-path groups, not only `/api` prefixes; the corrected filters rendered
backend request/P95 curves. Later production batches and screenshots established
the production path independently of that development test.

The November 19 screenshot with fresh heartbeats but zero frontend rates did not
prove a fault: idle reports carry no new business observations, and initial
counter samples do not reconstruct prior increments. November 22–24 evidence
subsequently showed paired records and point interaction. Keep these stages dated;
do not repeat earlier “frontend inactive/main not merged” notes as current status.

All browser reports are untrusted and bounded: 64 details per batch, 1000 log
lines per side of the detail query, finite journal/deduplication/retention. A
missing match is not proof that the backend never handled a request. Timing
differences include different measurement boundaries, not only network overhead.
No load/DDoS test, complete outage coverage or universal per-request trace is claimed.

## Maintenance

Use the existing service-grouped generator/current checkers for future reviewed
changes. Scoped table and paired-chart installers preserve other live panels and
take backups; they are not required again after the December 1 history merge.
The old 41/45-panel commands are historical stages, not current full-dashboard
installation sources. See [installation/recovery](SERVICE_DASHBOARDS_INSTALLATION.md)
and [correlation details](REQUEST_CORRELATION.md). No runtime change is performed
by this English guide.
