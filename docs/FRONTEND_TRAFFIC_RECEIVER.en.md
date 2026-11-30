# Browser traffic receiver and operating guide

[Hungarian history](FRONTEND_TRAFFIC_RECEIVER.md) · [Index](README.md) · [Deployment status](DEPLOYMENT_STATUS.md)

Updated December 1, 2026. This English counterpart consolidates the implemented
contract, installation boundaries and evidence from the original dated runbook.
It does not instruct the operator to repeat an already completed deployment.

## Components and contract

The receiver is a Python standard-library service, installed as
`/usr/local/lib/matchwise/frontend-traffic-receiver.py` and managed by
`matchwise-frontend-traffic.service`. It listens only on `127.0.0.1:9121`.
The public Caddy host exposes `/matchwise-telemetry/v1`; `/metrics` and `/health`
are local endpoints. The service uses a systemd state directory, DynamicUser,
128 MB memory limit and a 32-task limit.

The browser POST uses a JSON payload with `Content-Type: text/plain`. Both
schema v1 aggregates and schema v2 aggregates plus request details are accepted.
`frontend_telemetry_receiver_schema_version` is implementation version **3**,
not the version of every accepted browser payload.

Production origins are the exact strings `https://www.matchwise.tech` and
`https://matchwise.tech`, configured through the comma-separated
`FRONTEND_TRAFFIC_ORIGINS` service environment variable. They are distinct
origins even when one redirects to the other. No wildcard is used. Localhost
and preview origins require a separate, deliberate configuration.

| Response | Meaning |
| --- | --- |
| 204 | Valid batch accepted, or a recognized duplicate acknowledged |
| 400 | Invalid contract or malformed payload |
| 403 | Origin not allowed |
| 413 | Body exceeds the permitted size |
| 415 | Unsupported content type |
| 429 | Receiver acceptance-attempt limit reached |
| 503 | Request journal could not be persisted; delivery can be retried |

OPTIONS is available for allowed origins. CORS is a browser access restriction,
not authentication of telemetry or evidence that browser reports are genuine.

## Data, limits and storage

Aggregates describe normalized route groups, methods, starts, statuses, outcomes
and fetch-until-headers duration bins. Request details add a UUID or null ID,
route template, timestamps and duration. Raw paths, query strings, account data,
tokens and CV contents are not accepted contract fields.

The body limit is 60,000 bytes, the concurrency limit is 16 request handlers and
the socket timeout is five seconds. The acceptance-attempt limit is 600/minute.
Batch deduplication retains at most 8192 IDs for ten minutes and resets on
receiver restart. Duration/result series are cardinality-bounded. Schema v2
accepts at most 64 request details per batch.

The receiver fsyncs request details before returning 204. The journal lives in
`/var/lib/matchwise-frontend-traffic/requests.jsonl`, with 20 MB rotation and seven
archives. Alloy reads the active journal through its read-only bind and dynamic
file discovery. Frontend Loki streams use `job="matchwise_frontend_requests"`.
Aggregates remain authoritative for counts: details do not increment them again.

Request IDs are retained in log records, never ingestion labels. Repeated
ID-bearing records are collapsed by the Grafana table. This is bounded delivery
and correlation, not an exactly-once transaction log or distributed tracing.

## Read-only checks

On Oracle, use:

```bash
sudo systemctl status matchwise-frontend-traffic.service --no-pager
curl -fsS http://127.0.0.1:9121/health
curl -fsS http://127.0.0.1:9121/metrics
sudo docker compose logs --tail 60 alloy
```

The receiver being UP does not prove that reports are arriving. Inspect the
last-received timestamp, accepted batch count, schema implementation metric,
v2 detail counters and real API observations. Do not copy raw user logs into
shared reports. In a browser, make a normal API request, keep the page foreground
for 60–120 seconds and inspect the telemetry POST status and payload version.

## Installation and repair boundaries

The original receiver/Caddy/Prometheus rollout and frontend PR #11 were completed
through the supplied targeted helpers. Existing Oracle working files may differ
from its checkout HEAD; never reset them or replay old installers to match Git.

The request-correlation installer is for a reviewed clean checkout/future
deployment and rejects unsupported local modifications. Later scoped helpers
update table/chart JSON without restarting Grafana. They are not required again
merely because their commits were merged into `main`.

The November 24 diagnosis found the frontend redirecting from www to the apex
domain while only www was allowed. `scripts/enable-frontend-production-origins.py`
is the existing scoped repair: it preserves active origins, backs up its
drop-in, restarts only the receiver and checks local/public CORS with rollback
on failure. On November 30 both production origins returned 204. This does not
recover browser measurements that were never accepted.

Receiver restarts reset in-memory counters/deduplication; stored Prometheus
history and existing journal files remain. No restart is performed by this
documentation change. For transport diagnostics and exact pairing limits see
[detail metrics](FRONTEND_DETAIL_MONITORING.en.md) and [request correlation](REQUEST_CORRELATION.md).
