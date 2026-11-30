# Frontend API traffic measurement plan

[Hungarian original](FRONTEND_API_TRAFFIC_PLAN.md) · [Documentation index](README.md) · [Current status](DEPLOYMENT_STATUS.md)

Updated December 1, 2026. This is the English operational counterpart of the
November 18 implementation plan. The original conversation-by-conversation
chronology is historical; it is not an outstanding deployment checklist.

## Purpose and implemented architecture

The frontend is a static React application on Vercel. Its host CPU and RAM are
not exposed to this monitoring system. Instead, instrument the shared HTTP
helper in `src/api/http.js`, without changing its response, exception, logout,
JSON or 204 behavior. Browser fetch duration ends when response headers arrive;
it excludes body download and JSON parsing.

The browser sends one bounded report every **60 seconds** to
`https://grafana-r0cecq.duckdns.org/matchwise-telemetry/v1`. Caddy forwards only
that path to the Python receiver on `127.0.0.1:9121`. Prometheus scrapes its
aggregate metrics, and Grafana displays them beside backend logs from Loki.
No direct Vercel administration was needed to implement the source changes;
the project owner configured the build-time variables and deployed the frontend.

## Aggregate and request-level data

Schema v1 aggregates route groups, method, starts, outcomes, status and bounded
duration bins. Schema v2 retains those aggregates and adds at most 64 request
details per batch. Details carry a normalized route template, UUID request ID,
method, status/outcome, browser start/finish time and duration. IDs are read from
the backend response header and never become Prometheus or Loki ingestion labels.

Details follow a separate path: receiver journal `requests.jsonl` → Alloy →
Loki. Grafana joins `request_id` to backend `reqId`. The table and matched-request
chart use this join; the operational Average/P95 trend uses separate frontend
and backend populations. See [request correlation](REQUEST_CORRELATION.md).

## Limits and privacy

- No request bodies, CVs, credentials, query strings, user IDs or persistent
  client/session identifiers are collected by the browser telemetry contract.
- Health requests are excluded. Mock and real-mode metrics are separate; real
  mode indicates actual HTTP calls, not proof of a production user.
- Delivery can be delayed by batching, background tabs, network failures and
  retries. Browser wall clocks are not trusted as an audit source.
- Reports are bounded to 60,000 bytes. Receiver deduplication is bounded and
  in-memory, not an exactly-once or durable event ledger.
- Missing frontend observations do not mean zero traffic. Aggregate receipt
  time and backend event time can place the same activity in different windows.

## Evidence and maintenance

The operator supplied passing frontend tests/lint/build, repeated HTTP 204
reports and real auth/CV API observations through the initial SSH test. Later
production screenshots evidenced request-ID pairing, methods, backend error
codes and the matched-request chart. The November 30 read-only checks accepted
both `https://www.matchwise.tech` and `https://matchwise.tech` origins.

The December 1 repository merge preserves the existing feature tree exactly;
this documentation update does not deploy or restart anything. For current
setup and troubleshooting use the [receiver guide](FRONTEND_TRAFFIC_RECEIVER.en.md)
and [production activation guide](FRONTEND_PRODUCTION_ACTIVATION.en.md).
