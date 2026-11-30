# Frontend monitoring test through SSH

[Hungarian original](SSH_MONITORING_TEST.md) · [Full English Oracle guide](../docs/FRONTEND_SSH_TEST.en.md)

The separate `vite.monitoring-test.config.mjs` supports an optional Oracle-hosted
frontend test. It does not replace the ordinary Vite/Vercel configuration. Use
Node.js 24 and the frontend lockfile. Copy the config to the frontend root only
after checking any existing file.

The development server binds to `127.0.0.1:5173`, with strict port and explicit
allowed hostnames. Its `/api` proxy targets the Render backend, avoiding Oracle's
Grafana on port 3000. No public development port or wildcard host is required.

Before testing, the receiver operator must temporarily add the exact origin
`http://localhost:5173`, retaining both production origins and unrelated settings.
Record the change and test window. The existing drop-in is a template, not an
instruction to overwrite a customized live configuration.

From the separate frontend checkout:

```bash
npm ci
npm run test:telemetry
npm run lint
env VITE_FRONTEND_TELEMETRY_ENABLED=true \
  VITE_FRONTEND_TELEMETRY_REQUESTS_ENABLED=true \
  VITE_FRONTEND_TELEMETRY_URL=https://grafana-r0cecq.duckdns.org/matchwise-telemetry/v1 \
  VITE_USE_MOCK_API=false VITE_USE_MOCK_JOBS=false \
  npm run dev -- --config vite.monitoring-test.config.mjs
```

Add these options before the destination in the operator computer's established
SSH command, preserving its identity/host configuration:

```text
-N -o ExitOnForwardFailure=yes -L 127.0.0.1:5173:127.0.0.1:5173
```

Open exactly `http://localhost:5173`. Make a normal API operation, keep the page
foreground and inspect its first telemetry report after about 60 seconds.
Expect HTTP 204 and real observations, then verify Prometheus and Loki/Grafana.
V2 details require the response's request ID; an idle heartbeat is not a business
measurement. Browser duration ends at response headers. Reports from this test
are real-network observations, not identified production-user activity.

The November 18 controlled test evidenced tests/lint/build, repeated reports,
auth/CV observations and chart data. Production routing and later request-ID
correlation have separate evidence. See [current status](../docs/DEPLOYMENT_STATUS.md).

Finish by stopping Vite and the SSH tunnel with Ctrl+C. Restore only the recorded
temporary receiver change, keeping the production origins intact. A receiver
restart resets in-memory counters/deduplication, not stored Prometheus history.
Production telemetry needs neither this server nor the SSH tunnel. No test,
origin change or restart is executed by adding this English guide.
