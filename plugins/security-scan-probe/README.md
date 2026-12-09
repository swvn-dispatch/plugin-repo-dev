# Security scan probe

Non-production static fixture. The entrypoint never imports or calls the examples.
No server is started. `unlisted` hides the listing, but does not prevent publishing.

| Official rule | Expected result |
|---|---|
| `py/code-injection` | Critical 9.3, blocking |
| `py/sql-injection` | High 8.8, blocking |
| `py/http-response-splitting` | Medium 6.1 |
| `py/stack-trace-exposure` | Low bucket 5.4 |
| `py/overly-permissive-file` | Informational under repository policy |

Custom cases cover requests sessions, direct filesystem access, ctypes, and missing
subprocess, outbound-network and background-task capabilities. The v2 manifest
deliberately declares none. Inline suppressions cover an official SQL finding and
a custom session finding. Two unsuppressed session functions test occurrence isolation.

Expect required validation to fail on the critical/high cases. To test auto-merge
approvals, remove those two functions in a later update; a new-plugin manual hold
also remains independent of security approvals. Do not merge into production.
