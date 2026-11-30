# Service Comparison redesign and reading order

[Hungarian v6 design history](SERVICE_COMPARISON_REDESIGN.md) · [Index](README.md)

Updated December 1, 2026. The Hungarian document records the earlier version-six
redesign. The current service-grouped and correlation additions retain its aim:
compare services without mixing units, populations or missing observations.

## Reading the current view

1. Start with current checks and selected-period service summaries. HTTP probes,
   database reachability and metrics availability have different meanings.
2. Read operational frontend/backend Average or P95 trends together with their
   sample-count bars. These aggregate separate populations using Loki log time.
3. Use the matched-request chart for individual frontend/backend pairs at the
   same browser request start time. It does not average different request sets.
4. Inspect the request table for method, route, timings, statuses, backend code
   and UUID. It defaults to slowest frontend duration first; Time can be sorted
   in either direction. A point's data link can filter to that request.
5. Continue with availability, load, errors, HTTP access/error signals and detail
   sections. Consistent service colors and units support comparisons; genuinely
   unavailable metrics remain unavailable rather than becoming false zeroes.

The separately requested Backend Logs and generic Data Sources/Measurement Guide
sections remain removed from Comparison. This does not remove the independent
backend-log dashboard or Unified's own diagnostics.

## Interpretation and constraints

Vercel host CPU/RAM are not collected. Browser request durations are not host
utilization. Supabase transaction counts include internal services and other
clients; they are not backend HTTP counts. PostgREST waiting requests describe
its pool, not all PostgreSQL locks or waiting work. Two independent axes do not
make intersections meaningful or establish causation.

Frontend fetch time ends at response headers; backend duration measures server
processing. Their difference is not a pure network-time measurement. The
matched view retains at most 1000 log lines per side and depends on frontend
detail sampling/limits. The operational trend is not subject to that table cap.
Lines connect observations, not continuously measured values between requests.

## Versions, checks and installation history

The original v6 redesign preserved the then-reviewed queries while changing
visual hierarchy and labeling. Later v8/final-audit, bilingual and service-grouped
updates supersede its old panel numbering. Current generators and validators are
listed in [the service-grouped guide](SERVICE_DASHBOARDS_REDESIGN.md).

The operator confirmed the supplied dashboard updates were applied. Existing
scoped installers retain backups and rollback for a future deliberate update.
Do not rerun them only because the repository branches have been consolidated.
No dashboard JSON, query or running service is changed by this English document.
