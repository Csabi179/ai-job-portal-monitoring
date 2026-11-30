# Frontend monitoring test through an SSH tunnel

[Hungarian history](FRONTEND_SSH_TEST.md) · [Index](README.md)

Updated December 1, 2026. This is an optional controlled test path, not the normal
production deployment. Running these instructions can create real application
requests and requires deliberate operator action; none are run by the docs update.

## Topology and preparation

The frontend development server runs on Oracle `127.0.0.1:5173`. An SSH local
forward exposes it only on the operator computer's loopback interface. The browser
sends API calls through the separate Vite proxy to Render and telemetry to Oracle
HTTPS. This does not validate Vercel routing or production deployment.

Use Node.js 24 and the frontend lockfile. Copy the versioned
`frontend-test/vite.monitoring-test.config.mjs` into the frontend root only after
checking any existing file. It extends `vite.config.js`, binds to loopback with
strict port 5173 and allows only localhost/127.0.0.1 hostnames. Its `/api` proxy
targets Render, avoiding the Oracle Grafana service on port 3000.

The receiver must temporarily allow **exactly** `http://localhost:5173` in addition
to its existing production origins. The versioned local-test drop-in is a template,
not permission to overwrite live overrides. Preserve existing settings, record the
test window and backup, and remove only the test-specific change afterward.
No wildcard or public development port is needed.

## Start the controlled frontend

From the separate frontend checkout after dependency installation:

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

These values affect only this process; there is no need to change the normal
frontend configuration or create a credential-bearing `.env` file.

On the operator computer, add the following options **before the destination**
in the existing SSH command, retaining its established identity/host settings:

```text
-N -o ExitOnForwardFailure=yes -L 127.0.0.1:5173:127.0.0.1:5173
```

Do not copy private keys or enable agent forwarding. Open exactly
`http://localhost:5173` in the browser; `http://127.0.0.1:5173` is a different
Origin and is not authorized by the localhost origin setting alone.

## Observe and finish

Make a normal API operation and keep the tab foreground for at least one minute.
Expect telemetry HTTP 204 approximately every 60 seconds. Inspect real
starts/results and, when enabled, v2 request IDs; then verify accepted reports,
Prometheus metrics and Loki/Grafana pairing. An empty heartbeat alone does not
prove business instrumentation. Initial counter samples/rate windows can delay
visible traffic curves; missing observations are not proof of zero traffic.

The November 18 test evidenced frontend tests/lint/build, Vite readiness, tunneled
page loading, repeated 204 reports, auth/CV events and traffic/latency charts.
Later production verification is separate. `mode=real` also includes controlled
real-network test activity and must not be equated to an identified production user.

Finish with Ctrl+C in the Vite and SSH terminals. Restore only the recorded
test-specific receiver setting; retain both production origins and any unrelated
settings. A receiver restart resets its in-memory counters/deduplication but not
stored Prometheus history. Closing a test page naturally stops its heartbeats.
The short [frontend-copy guide](../frontend-test/SSH_MONITORING_TEST.en.md)
documents the same procedure for the frontend repository.
