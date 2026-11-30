# Dashboard final audit: historical scope and current status

[Hungarian original](DASHBOARD_FINAL_AUDIT.md) · [Index](README.md) · [Current status](DEPLOYMENT_STATUS.md)

Updated December 1, 2026. The original November 19 audit reviewed Unified v10
and Comparison v8 before the later service-grouped and request-correlation
extensions. Its exact old layouts/panel counts must not be presented as today's
models. The operator applied updates through targeted files rather than a blanket
checkout reset; merging the already applied work does not require redeployment.

## Historical Comparison audit

The requested Backend Logs and generic Data Sources/Measurement Guide sections
were removed, while frontend detail measurements and interpretation notes were
retained. Query changes were explicitly recorded in `docs/dashboard-query-audit.json`.
Missing measurements did not become zero values, and current availability was
guarded by the corresponding exporter scrape. Frontend and backend duration
definitions remained distinct; backend log time was not assumed to be browser
end-to-end time. Detailed layout/query preservation checks covered the reviewed
historical models, not arbitrary future versions.

## Historical Unified audit

The audit corrected misleading current-health displays, selected-range/error
queries, route/status tables, table column transformations and application latency
context. It retained real measurements and exposed gaps instead of inventing
traffic or latency. Later work changed the API card to an estimated selected-range
total and removed unavailable Vercel host CPU/RAM placeholders.

## What is current

Both primary dashboards have English and Hungarian editions with stable UIDs;
only HU titles carry a language suffix. The service-grouped generator supersedes
the old translation-dictionary layout. Current Comparison additionally includes
Average/P95 trends, sample counts, an ID-paired chart and a request table with
method/error code. See [the current comparison guide](SERVICE_COMPARISON_DASHBOARD.en.md)
and [request correlation](REQUEST_CORRELATION.md), rather than replaying the old
final-audit installer against modern panel IDs.

Historical browser access was initially blocked by login, so early previews were
layout-only. Later operator screenshots and the November 19 visual audit provide
their own dated evidence; they do not prove every later state or failure mode.
No new authenticated rendering audit or runtime change is performed here.

## Repeatable historical regression tests

The five missing JSON fixtures are restored byte-for-byte from two existing
Git revisions. `scripts/test_dashboard_final_audit.py` and the validator are not
edited. These data files live outside Grafana provisioning and cannot change
live dashboards. See [fixture provenance](testing/HISTORICAL_DASHBOARD_FIXTURES.md).
Current dashboard checks remain separate:

```bash
python3 scripts/check-service-dashboards.py grafana/provisioning/dashboards/json
python3 scripts/check-request-correlation-dashboard.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

These are local checks. Successful parsing/layout/regression tests are not proof
of production datasource freshness, account permissions or Telegram delivery.
