"""Static-analysis fixture. Do not distribute or install this test plugin."""

import os


def codeql_permission_fixture(path):
    """Intentionally permissive permissions for CodeQL; never called by the plugin."""
    os.chmod(path, 0o777)


class Plugin:
    name = "CodeQL Smoke Test"
    version = "1.0.0"
    description = "Test-only fixture for the registry's CodeQL workflow."
    author = "sethwv"

    def run(self, action, params, context):
        if action != "status":
            return {"status": "error", "message": f"Unknown action: {action}"}
        return {"status": "ok", "message": "CodeQL smoke test fixture is loaded."}
