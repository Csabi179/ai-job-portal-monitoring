# Frontend detail metrics and interpretation

[Hungarian historical guide](FRONTEND_DETAIL_MONITORING.md) · [Index](README.md)

Updated December 1, 2026. The original guide describes receiver metrics v2;
the current receiver implementation metric is **3**, accepting payload schemas
v1 and v2. The metrics below remain part of the current aggregate/diagnostic path.

## What is shown

Frontend panels distinguish API starts, HTTP responses, network failures,
aborts, latency until response headers, route totals, in-flight work, report
freshness, delivery snapshots and receiver rejections/rate limits. Real and
partially mocked traffic are separated through `mode=real|partial_mock`.

| Metric or family | Meaning |
| --- | --- |
| `frontend_api_results_total` | Results by mode, route, method, outcome and status |
| `frontend_api_fetch_headers_seconds` | Bounded duration histogram |
| `frontend_api_fetch_headers_max_seconds` | Maximum reported duration since receiver restart |
| `frontend_telemetry_mode_last_received_timestamp_seconds` | Last unique accepted report for each mode |
| `frontend_telemetry_reported_inflight` | Last reporting page's in-flight snapshot |
| `frontend_telemetry_reported_window_*` | Reported window start, end, length and signed age |
| `frontend_telemetry_reported_delivery` | Last page's cumulative delivery diagnostics, by kind |
| `frontend_telemetry_reported_delivery_max` | Largest observed page value since receiver restart |
| `frontend_telemetry_reports_with_delivery_issue_total` | Unique accepted reports containing a positive diagnostic issue counter |
| `frontend_telemetry_request_records_total` | Accepted v2 request details |
| `frontend_telemetry_request_records_without_id_total` | Details lacking a usable backend ID |
| `frontend_telemetry_reported_dropped_requests_total` | Request details reported dropped by browsers |

The four delivery kinds are sent batches, failed attempts, dropped batches and
dropped observations. Receiver acceptance, duplicate, rejection and rate-limit
counters describe ingestion, not exclusively business activity.

## Interpretation limits

There is no persistent browser/client ID. Consecutive reports may come from
different pages, so delivery snapshots must not be added or differenced as a
global failure counter. A batch contains the delivery snapshot from before its
own acknowledgement; an identical retry retains that same snapshot.

Reported in-flight work is not the sum across all users. Reported window age is
receiver time minus browser window end, affected by clock skew, background tabs
and retries; negative values are retained. Maxima are receiver-lifetime values,
not necessarily maxima inside the selected dashboard range.

HTTP error percentage uses observed HTTP responses as its denominator and
excludes network failures/aborts. No-response intervals do not become invented
0% errors. The first stored counter sample may already be positive, so early
events can be absent from rates. Selected-range API calls are estimated using
`increase`, not an exact ledger; see [range counts](FRONTEND_SELECTED_RANGE_COUNT.md).

Current-state panels can require a recent real report and a healthy scrape.
Historical selected-range counts must not disappear merely because the browser
is currently inactive. Mock reports cannot refresh the real-mode freshness gate.

## Request details and evidence

Schema v2 request details are a separate bounded Loki path, not another count
source. The ID-matched table includes method, route, durations, statuses, backend
error code and Request ID. The individual chart shares browser start time for
both durations; the Average/P95 operational graph uses separate log populations.
See [correlation, limits and click links](REQUEST_CORRELATION.md).

Operator screenshots evidenced real request batches, frontend/backend curves and
later paired records. They do not prove complete coverage, load capacity or every
failure mode. No new metrics or runtime changes are introduced by this English
guide; old installation commands in the Hungarian chronology are historical.
