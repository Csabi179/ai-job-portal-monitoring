# Service Comparison: current repository and evidence status

[Hungarian historical status](SERVICE_COMPARISON_STATUS.md) · [Index](README.md) · [Deployment status](DEPLOYMENT_STATUS.md)

Reviewed December 1, 2026. This is the current English counterpart; the original
November 19 chronology is retained as historical evidence, not outstanding work.

## Implemented and evidenced

- Render CPU/RAM collection uses the existing Metrics API collector/systemd timer.
- Browser aggregates arrive every 60 seconds through Oracle HTTPS. Request
  details use bounded JSONL → Alloy → Loki and UUID correlation.
- English/Hungarian Comparison and Unified dashboards are provisioned separately.
- Comparison retains the operational Average/P95 and sample-count views, plus
  an individual matched-request chart and method/error-code table.
- Point data links retain the clicked row's full Request ID and filter the
  same language dashboard/table while preserving the selected time window.
- Supabase metrics supply database/resource context; no transaction-to-HTTP
  equivalence or causal anomaly diagnosis is inferred.
- The four backend resource/HTTP-signal rules plus twelve base rules total
  **16 permanent rules**. Telegram firing/resolved evidence is recorded per test;
  not every rule has been individually exercised live.

The operator's November 22–24 screenshots evidenced populated methods/error
codes, matched durations, successful point filtering and later real traffic.
The November 30 read-only checks returned frontend HTTP 200, Grafana database
`ok`, and telemetry OPTIONS 204 with the correct allow-origin for both production
domains. These checks do not prove ongoing traffic freshness or every failure path.

## Repository consolidation

On December 1, `main` incorporated the existing request-correlation feature
branch. The merge tree is exactly the feature tree at `06d6682`; no new program
or runtime configuration edit was needed. This presentation-preparation work
changes documentation/diagram assets and restores missing historical test data.
It does not deploy to Oracle or redeploy the frontend/backend.

The operator's Oracle files were previously applied individually. Its checkout
HEAD is not evidence of the versions of those live files. Do not pull/reset or
rerun installers just to align the checkout with the merged Git history.

## Remaining verification boundaries

The paired view has a 64-details-per-browser-batch limit and a 1000-lines-per-side
query cap. Missing pairs can result from collection delay or query boundaries.
Anonymous browser data is not an authenticated audit log. Frontend/network failures
without an exposed request ID cannot be assigned a backend match.

The demo still requires an operator check of current authenticated dashboard
data and team account permissions. Telegram contact-point testing verifies
delivery only; a full firing/resolved test is a separate deliberate operation.
This documentation work executes neither. No general load/DDoS test, complete
disaster recovery or full external VM-outage monitoring is claimed.
