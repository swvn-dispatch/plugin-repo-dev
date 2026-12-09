"""Deliberately unsafe, uncalled fixtures for official CodeQL queries."""

import os
import sqlite3
import traceback

from flask import Flask, Response, request

app = Flask(__name__)  # Static route models only. No server is started.


@app.route("/critical")
def critical_code_injection():
    # py/code-injection: 9.3, blocking.
    return str(eval(request.args["expression"]))


@app.route("/high")
def high_sql_injection():
    # py/sql-injection: 8.8, blocking.
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("SELECT '" + request.args["name"] + "'")
    return str(cursor.fetchall())


@app.route("/medium")
def medium_header_injection():
    # py/http-response-splitting: 6.1, medium.
    response = Response()
    response.headers["X-Probe-" + request.args["header"]] = "probe"
    return response


@app.route("/low")
def low_stack_trace_exposure():
    # py/stack-trace-exposure: 5.4, repository low bucket.
    try:
        raise ValueError("Deliberate scan fixture")
    except ValueError:
        return traceback.format_exc()


def informational_permissions(path):
    # py/overly-permissive-file: 7.8, downgraded by repository policy.
    os.chmod(path, 0o777)


@app.route("/suppressed")
def suppressed_sql_injection():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("SELECT '" + request.args["item"] + "'")  # codeql[py/sql-injection] Intentional static fixture.
    return str(cursor.fetchall())
