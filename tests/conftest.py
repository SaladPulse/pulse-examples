"""Run a script with canned API answers: no network."""
import contextlib
import io
import pathlib
import runpy
import sys

import pytest

SCRIPTS = pathlib.Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import pulse_http  # noqa: E402


class Response:
    def __init__(self, body, status=200):
        self.status_code = status
        self._body = body

    def json(self):
        return self._body


@pytest.fixture
def run_script(monkeypatch):
    def run(name, answers, *args, status=200):
        """answers: {path: body}. Returns what the script printed."""
        calls = []

        def fake_get(url, params=None, timeout=None):
            path = url.replace(pulse_http.BASE, "")
            calls.append((path, params))
            return Response(answers[path], status)

        monkeypatch.setattr(pulse_http.requests, "get", fake_get)
        monkeypatch.setattr(sys, "argv", [name, *args])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            runpy.run_path(str(SCRIPTS / name), run_name="__main__")
        run.calls = calls
        return out.getvalue()

    return run
