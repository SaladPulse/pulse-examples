"""Shared GET helper for the scripts: base URL, timeout and a readable error instead of a traceback."""
import sys

import requests

BASE = "https://altpulse.pro/api/v1"


def get(path: str, **params):
    try:
        response = requests.get(BASE + path, params=params, timeout=30)
    except requests.RequestException as error:
        sys.exit("network error: %s" % error)
    if response.status_code >= 400:
        try:
            detail = response.json().get("detail", "")
        except ValueError:
            detail = ""
        sys.exit("HTTP %d %s" % (response.status_code, detail))
    return response.json()
