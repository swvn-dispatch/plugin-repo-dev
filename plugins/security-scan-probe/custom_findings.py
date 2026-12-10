"""One uncalled sandbox-bypass fixture."""


def session_bypass():
    import requests
    return requests.Session()
