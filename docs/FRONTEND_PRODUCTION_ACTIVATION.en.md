# Production frontend telemetry activation

[Hungarian history](FRONTEND_PRODUCTION_ACTIVATION.md) · [Index](README.md) · [Current status](DEPLOYMENT_STATUS.md)

Updated December 1, 2026. Production activation and the subsequent request-level
extension have already been evidenced by operator screenshots. These steps are
for a deliberate future change/recovery, not a request to redeploy now.

## Source and build configuration

The production frontend must contain the monitoring code and invoke it through
the shared HTTP helper. Changing environment settings cannot add instrumentation
to an older source revision. The original aggregate feature was merged through
frontend PR #11; the request-correlation contract was verified against the later
merged source referenced in [REQUEST_CORRELATION.md](REQUEST_CORRELATION.md).
Review current source changes before any future merge; do not overwrite newer
application work with the old monitoring branch.

The Vercel project owner configures **Production** build-time variables:

| Variable | Value |
| --- | --- |
| `VITE_FRONTEND_TELEMETRY_ENABLED` | `true` |
| `VITE_FRONTEND_TELEMETRY_URL` | `https://grafana-r0cecq.duckdns.org/matchwise-telemetry/v1` |
| `VITE_FRONTEND_TELEMETRY_REQUESTS_ENABLED` | `true` for schema v2 request details |

These are public frontend settings, not secrets. Check that real-mode API/jobs
configuration is used: mock-only operations cannot supply real HTTP measurements.
Do not expose backend/Supabase/Telegram secret keys through `VITE_` variables.
Preview and development origins are not automatically allowed.

Vite embeds the values at build time. An intended change requires a new production
build/deployment; editing a setting does not change JavaScript already downloaded
by a browser. The frontend's automatic deployment belongs to the Vercel project,
independently of monitoring-repository merges and Oracle file updates.

## Verify the complete path

1. Open the production frontend and perform a normal API operation.
2. Keep the tab foreground for 60–120 seconds.
3. In browser Network, find the `matchwise-telemetry/v1` POST and verify HTTP 204.
4. Verify `interval_ms=60000`, schema v2 when details are enabled, real-mode flags,
   and observations produced by the operation. Empty idle heartbeats are valid.
5. On Oracle, distinguish receiver health from recent accepted batches and Loki
   detail delivery. For a known request, compare its UUID, timings and statuses
   in the table; inspect the matched chart separately.

Both `https://www.matchwise.tech` and `https://matchwise.tech` must be allowed by
the receiver. On November 24 the www→apex redirect exposed a www-only allowlist;
the documented repair preserves other origins. The November 30 read-only check
returned 204 for both production origins. A 403 indicates an origin/configuration
problem; a 204 with no request details requires checking flags, actual API use,
the response ID header and journal/Alloy collection.

## Disable or recover deliberately

To disable collection in a future release, set the enabled flag to `false` and
create a new production build. Disabling only request capture retains aggregates
while removing new v2 detail observations. A Vercel rollback must select a known
compatible source/build configuration; Oracle monitoring of other services is
independent. No Vite server or SSH tunnel is needed for production reporting.

## Recorded activation history

The original rollout included a failed HTTPS Git push, successful branch push,
preview login restrictions, a PR validation retry caused by an older GitHub CLI,
then successful frontend merge/deploy and real telemetry. Those incidents are
resolved historical stages, not outstanding access/deployment tasks. Later
screenshots evidenced method/error-code columns and matched timings. A new full
Vercel administration audit was not performed for this documentation update.
