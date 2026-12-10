"""Inert entrypoint. Deliberately does not import the finding fixtures."""


class Plugin:
    name = "Security Scan Probe"
    version = "0.1.0"
    description = "Static-only security scan fixtures."
    author = "sethwv"

    def run(self, action, params, context):
        return {"status": "error", "message": "Scan fixture only; execution is disabled."}
