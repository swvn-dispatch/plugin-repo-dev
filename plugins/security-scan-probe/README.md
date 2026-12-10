# Security scan probe

Non-production static fixture. The entrypoint never imports or calls the examples.
Do not install or publish.

- `custom_findings.py`: one `plugin/sandbox-bypass/requests-session-api` finding.
- `official_findings.py`: one `py/insecure-temporary-file` finding, suppressed by
  a standalone `codeql[...]` comment immediately above the call.

Expected: zero blocking findings, one sandbox finding and one suppressed finding.
New-plugin/manual-review holds still apply independently of ledger approvals.
