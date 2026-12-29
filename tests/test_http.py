import pytest
import requests

import pulse_http


def test_network_error_is_a_message_not_a_traceback(monkeypatch):
    def broken(*args, **kwargs):
        raise requests.ConnectionError("unreachable")

    monkeypatch.setattr(pulse_http.requests, "get", broken)
    with pytest.raises(SystemExit, match="network error: unreachable"):
        pulse_http.get("/overview")
