# MatchWise documentation / dokumentáció

Reviewed **December 1, 2026**. Every Hungarian guide below has an English
counterpart or an English section in the shared file. English-only documents do
not require a Hungarian copy. Dated incident/test records remain historical;
read [current deployment status](DEPLOYMENT_STATUS.md) before old install commands.

Start with the [architecture and operations guide](MONITORING_GUIDE.md),
[English architecture diagram](architecture/README.en.md) and
[current Service Comparison guide](SERVICE_COMPARISON_DASHBOARD.en.md).

## Architecture, operation and evidence

| Topic | English | Magyar |
| --- | --- | --- |
| Current deployment/repository status | [Shared EN/HU](DEPLOYMENT_STATUS.md) | [Shared EN/HU](DEPLOYMENT_STATUS.md) |
| Architecture and operations | [Guide](MONITORING_GUIDE.md) | — |
| Installation and recovery | [Guide](installation-guide.md) | — |
| Stack/data-flow diagrams | [English diagram and guide](architecture/README.en.md) | [Magyar ábra és leírás](architecture/README.md) |
| Monitoring plan | [English](monitoring-plan.en.md) | [Magyar](monitoring-plan.md) |
| Verification/evidence log | [Shared test log](monitoring-tests.md) | — |
| HTTPS access | [English](GRAFANA_HTTPS_ACCESS.en.md) | [Magyar](GRAFANA_HTTPS_ACCESS.md) |
| Render logging | [English](RENDER_LOGGING_RUNBOOK.en.md) | [Magyar](RENDER_LOGGING_RUNBOOK.md) |
| Render resource collection | [Shared EN/HU](RENDER_METRICS_COLLECTOR.md) | [Shared EN/HU](RENDER_METRICS_COLLECTOR.md) |
| Supabase metrics and evidence | [English](SUPABASE_METRICS.en.md) | [Original with HU additions](SUPABASE_METRICS.md) |

## Dashboards and browser telemetry

| Topic | English | Magyar |
| --- | --- | --- |
| Service Comparison operation/history | [English](SERVICE_COMPARISON_DASHBOARD.en.md) | [Original](SERVICE_COMPARISON_DASHBOARD.md) |
| Comparison status | [English](SERVICE_COMPARISON_STATUS.en.md) | [Historical original](SERVICE_COMPARISON_STATUS.md) |
| Comparison redesign | [English](SERVICE_COMPARISON_REDESIGN.en.md) | [Historical original](SERVICE_COMPARISON_REDESIGN.md) |
| Implementation status | [Shared EN/HU](SERVICE_COMPARISON_PLAN.md) | [Shared EN/HU](SERVICE_COMPARISON_PLAN.md) |
| Service-grouped layout | [Shared EN/HU](SERVICE_DASHBOARDS_REDESIGN.md) | [Shared EN/HU](SERVICE_DASHBOARDS_REDESIGN.md) |
| Dashboard installation/recovery | [English with HU summary](SERVICE_DASHBOARDS_INSTALLATION.md) | [HU summary](SERVICE_DASHBOARDS_INSTALLATION.md) |
| Dashboard language identities | [Guide](DASHBOARD_LANGUAGES.md) | — |
| Final audit and historical fixtures | [English](DASHBOARD_FINAL_AUDIT.en.md) | [Historical original](DASHBOARD_FINAL_AUDIT.md) |
| Visual audit evidence | [Record](DASHBOARD_VISUAL_AUDIT.md) | — |
| Grafana 13 storage verifier | [Guide](GRAFANA13_PROVISIONING_VERIFICATION.md) | — |
| Browser API measurement plan | [English](FRONTEND_API_TRAFFIC_PLAN.en.md) | [Original](FRONTEND_API_TRAFFIC_PLAN.md) |
| Browser traffic receiver | [English](FRONTEND_TRAFFIC_RECEIVER.en.md) | [Original/history](FRONTEND_TRAFFIC_RECEIVER.md) |
| Detail metric semantics | [English](FRONTEND_DETAIL_MONITORING.en.md) | [Original](FRONTEND_DETAIL_MONITORING.md) |
| Production activation | [English](FRONTEND_PRODUCTION_ACTIVATION.en.md) | [Original/history](FRONTEND_PRODUCTION_ACTIVATION.md) |
| SSH/Vite testing | [English](FRONTEND_SSH_TEST.en.md) | [Original/history](FRONTEND_SSH_TEST.md) |
| Frontend-copy SSH guide | [English](../frontend-test/SSH_MONITORING_TEST.en.md) | [Magyar](../frontend-test/SSH_MONITORING_TEST.md) |
| Selected-range API count | [Shared EN/HU](FRONTEND_SELECTED_RANGE_COUNT.md) | [Shared EN/HU](FRONTEND_SELECTED_RANGE_COUNT.md) |
| Request correlation/chart/click links | [Guide](REQUEST_CORRELATION.md) | — |

## Alerting and tests

| Topic | English | Magyar |
| --- | --- | --- |
| Alerting plan | [English](alerting-plan.en.md) | [Magyar](alerting-plan.md) |
| Original twelve-rule test procedures | [English](alert-rule-tests.en.md) | [Magyar](alert-rule-tests.md) |
| Additional backend rules and timing | [Shared EN/HU](SERVICE_COMPARISON_ALERTS.md) | [Shared EN/HU](SERVICE_COMPARISON_ALERTS.md) |
| Controlled synthetic test/cleanup | [Shared EN/HU](SERVICE_COMPARISON_ALERT_TEST.md) | [Shared EN/HU](SERVICE_COMPARISON_ALERT_TEST.md) |
| HTTP signals and one-minute probes | [Shared EN/HU](SECURITY_OVERVIEW_AND_FREQUENT_PROBES.md) | [Shared EN/HU](SECURITY_OVERVIEW_AND_FREQUENT_PROBES.md) |
| Repeatable tests | [Shared EN/HU](testing/README.md) | [Shared EN/HU](testing/README.md) |
| Historical fixture provenance | [Guide](testing/HISTORICAL_DASHBOARD_FIXTURES.md) | — |

The current configured total is **16 permanent alert rules**. The original twelve
rule procedures and older three-rule synthetic tests document their own scope,
not a completed live test of every current rule. Current evidence limits are
explicit in the [test log](monitoring-tests.md).

English counterparts consolidate current procedures and the meaning of historical
evidence; they do not repeat every obsolete intermediate command as an active
instruction. Maintain both sides of paired guides and this index when updating
them. Keep credentials, private logs and personal data outside documentation.
