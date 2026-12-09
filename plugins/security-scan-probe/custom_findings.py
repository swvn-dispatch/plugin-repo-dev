"""Uncalled fixtures for sandbox bypass and undeclared capability queries."""


def session_bypass():
    import requests
    return requests.Session()


def separate_session_bypass():
    # Same API, different occurrence: approving session_bypass must not cover it.
    import requests
    return requests.Session()


def suppressed_session_bypass():
    import requests
    return requests.Session()  # codeql[plugin/sandbox-bypass/requests-session-api] Intentional static fixture.


def filesystem_bypass(path):
    import io
    return io.open(path, "w")


def native_access():
    import ctypes
    return ctypes.c_int(1)


def undeclared_subprocess():
    import subprocess
    return subprocess.run(["echo", "scan-fixture"], check=False)


def undeclared_outbound_network():
    import requests
    return requests.get("https://example.invalid/scan-fixture", timeout=1)


def undeclared_background_task(context):
    return context["dispatch_task"](lambda: None)
