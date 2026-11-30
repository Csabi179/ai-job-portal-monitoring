# MatchWise monitoring architecture and data flows

[Hungarian diagram and guide](README.md) · [Documentation index](../README.md)

Reviewed December 1, 2026 against the consolidated repository. This is the
monitoring architecture, not a trace of every internal application dependency.
It includes browser telemetry, both Render collection paths, Supabase metrics,
the 16-rule alerting configuration and authenticated team access.

![MatchWise monitoring architecture, English](matchwise-stack.en.svg)

- [Editable English diagrams.net source](matchwise-stack.en.drawio)
- [Zoomable English SVG](matchwise-stack.en.svg)
- [Editable Hungarian source](matchwise-stack.drawio)
- [Hungarian SVG](matchwise-stack.svg)

## Components and deployment locations

The React frontend is hosted on Vercel and runs in users' browsers. Its shared
HTTP helper measures fetch until response headers and reads the backend request
ID. The Express backend and Pino logs run on Render. Supabase supplies application
data and its separate privileged Metrics API.

Oracle runs six base Compose services—Prometheus, Grafana, Node Exporter, Blackbox
Exporter, Loki and Alloy—plus Caddy in the public profile. Python collectors and
the browser receiver are systemd services, not extra application containers.
Private environment/state files and persistent volumes stay outside Git.

## Main flows

1. Browser reports every 60s → Caddy HTTPS telemetry path → local receiver.
2. Receiver aggregate metrics → Prometheus; v2 request journal → Alloy → Loki.
3. Render Pino → Logs API → Python collector → deduplicated JSONL → Alloy → Loki.
   Backend log time uses the original Render event timestamp; frontend journal
   ingestion time is distinct from its stored browser request timestamps.
4. Render Metrics API → Python resource collector → atomic .prom → Node Exporter
   → Prometheus. Node Exporter also exposes Oracle host metrics/collector heartbeat.
5. Backend/frontend/local HTTP probes through Blackbox, normal exporter scrapes
   and Supabase metric scrapes run every 60s in the committed configuration.
6. PromQL/LogQL → Grafana dashboards and 16 permanent alert rules → Telegram
   team group. Notification evidence remains specific to tested rules.
7. Team/operator browser → Caddy → Grafana login and actual account permissions.
   Monitoring configuration updates are reviewed/manual; merging Git history
   does not automatically deploy to Oracle.

Grafana joins frontend `request_id` to backend `reqId` without turning IDs into
Prometheus/Loki ingestion labels. Both durations in the matched-request chart
share browser start time. The separate Average/P95 operational graph continues
to summarize different observed populations and uses log time.

## Access and limits

Both production origins are allowed explicitly: `https://matchwise.tech` and
`https://www.matchwise.tech`. Internal management endpoints remain loopback-only;
public web access is through Caddy TCP 80/443. Users and ACLs are persisted in
Grafana's database. Dashboard visibility is not datasource-level isolation.

Browser details are bounded to 64 per batch and 1000 log lines per query side.
Reports are untrusted; missing observations are not zero traffic. No Vercel host
CPU/RAM, browser Web Vitals or internal AI-provider spans are collected. Supabase
transactions are not backend HTTP counts. API health probes are not complete
business tests, and a VM cannot reliably report its own total loss.

## Editing and verification

The `.drawio` files are the editable documentation sources; open them in
diagrams.net. The corresponding SVGs are presentation exports. Both editions
were parsed for XML structure, unique IDs, parent containment and orthogonal
paths, then rendered locally for visual review. No runtime configuration or
authenticated production dashboard was changed to create them.

`build_stack_diagram.py` is retained unchanged as the **legacy November baseline
generator**. It does not describe the refreshed diagram and would overwrite the
Hungarian assets with the old model; do not use it to regenerate these current
presentation assets. Editing that program is outside this documentation-only
request. Older screenshots and test results retain their dated scope in the
[evidence log](../monitoring-tests.md).
