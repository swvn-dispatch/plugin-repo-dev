# CodeQL smoke test

Test-only, unlisted plugin. Do not merge this fixture into the published registry
or install it in Dispatcharr. `unlisted` hides discovery, but does not prevent
publishing or installation.

Expected workflow behavior:

- Python runs two standard query shards and one custom-query worker.
- JavaScript runs in its own analysis worker.
- `plugin.py` intentionally contains `os.chmod(path, 0o777)`, which should produce
  `py/overly-permissive-file` in raw SARIF.
- That finding appears in the existing low severity or informational report
  block with its policy reason, not as a blocking high-severity finding.
- The plugin's `status` action never invokes the permission-changing fixture.

The trusted base branch must contain the parallel CodeQL implementation and
informational policy before opening the test PR. A new plugin independently
requires maintainer review, even when its CodeQL findings are informational.
Remove or close this fixture after testing. This is a happy-path and downgrade
smoke test, not a test of blocking findings or failed workers.
