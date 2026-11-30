# Historical dashboard regression fixtures

[Testing overview](README.md) · [Documentation index](../README.md)

The December 1 documentation review found five `FileNotFoundError` failures in
`scripts/test_dashboard_final_audit.py`. That unchanged historical test reads
its data beside the script. Its validator describes the November 19 layout,
not the later service-grouped/request-correlation models.

Restore the exact historical files at the paths the existing test expects:

| Fixture under `scripts/` | Existing source revision | Original source path |
| --- | --- | --- |
| `baseline-comparison.json` | `f42a936b6c4446b8cbb14d60a98d0aef837cdb83` | `grafana/provisioning/dashboards/json/matchwise-service-comparison.json` |
| `baseline-unified.json` | `f42a936b6c4446b8cbb14d60a98d0aef837cdb83` | `grafana/provisioning/dashboards/json/matchwise-unified-monitoring.json` |
| `matchwise-service-comparison.json` | `75c65c454e89e6528bb93a46bdccaf3a597317b7` | `grafana/provisioning/dashboards/json/matchwise-service-comparison.json` |
| `matchwise-unified-monitoring.json` | `75c65c454e89e6528bb93a46bdccaf3a597317b7` | `grafana/provisioning/dashboards/json/matchwise-unified-monitoring.json` |
| `dashboard-query-audit.json` | `75c65c454e89e6528bb93a46bdccaf3a597317b7` | `docs/dashboard-query-audit.json` |

These are unmodified Git blobs, not newly generated or weakened expectations.
No Python test/validator code is changed, and all assertions remain active.
The fixtures are **not deployed dashboards**: Grafana watches only its configured
`grafana/provisioning/dashboards/json` directory. Do not copy these old snapshots
into that directory or use them as a current production installation source.

Run the unchanged regression test or the complete local suite:

```bash
python3 -m unittest discover -s scripts -p 'test_dashboard_final_audit.py'
python3 -m unittest discover -s scripts -p 'test_*.py'
```

Some tests start loopback HTTP servers and need local socket access. On Windows,
Git CRLF checkout conversion can make the generator's byte-equality test fail
even when the committed JSON is LF. Use an LF-preserving checkout for that test;
this documentation update does not edit the deployed dashboard JSON to hide it.
Current dashboard generation, language parity and request-correlation checks are
separate from these historical fixtures. No production service or Telegram send
is exercised by the local regression suite.
