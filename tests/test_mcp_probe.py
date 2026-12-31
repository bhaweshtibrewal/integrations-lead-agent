"""The probe against the invented server on 127.0.0.1. No other address is ever used."""
import contextlib
import importlib.util
import io
import json
import os
import pathlib
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills/integrations-lead-agent/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


probe, sample = load("mcp_probe"), load("sample_server")
TOKEN = "test-token-not-real"
os.environ["PROBE_TEST_TOKEN"] = TOKEN
SIGNED = ("--token-env", "PROBE_TEST_TOKEN")


def run(server, *extra):
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        return call(f"http://127.0.0.1:{server.server_address[1]}/mcp", *extra)
    finally:
        server.shutdown()
        server.server_close()


def call(*args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = probe.main([*args, "--timeout", "3"])
    assert TOKEN not in out.getvalue()
    return code, out.getvalue()


def test_first_version_shows_every_planted_mistake():
    code, out = run(sample.make(), *SIGNED)
    assert code == 1 and "6 FAIL, 4 LOOK, 3 ok" in out, out
    for words in ("only the older handshake", "no S256", "strange web page (Origin) is served", "500 with an HTML page", "no title: search_orders [Claude]",
                  "says read-only, but the name says it writes: delete_order"):
        assert words in out, words + "\n" + out


def test_repaired_version_passes():
    code, out = run(sample.make(good=True), *SIGNED)
    assert code == 0 and "0 FAIL, 0 LOOK, 10 ok" in out and "Not seen" in out, out


def test_without_a_token_the_tools_are_not_called_fine():
    for good in (True, False):
        code, out = run(sample.make(good=good))
        assert "Tools\n  NOT CHECKED" in out and "cannot tell without a valid token" in out, out


def test_wrong_token_says_so():
    os.environ["PROBE_WRONG"] = "nope"
    code, out = run(sample.make(good=True), "--token-env", "PROBE_WRONG")
    assert "the token was refused" in out, out


def test_open_door_is_named():
    code, out = run(sample.make(open_door=True))
    assert "answers without any sign-in" in out, out


def test_save_compare_and_never_overwrite():
    with tempfile.TemporaryDirectory() as d:
        f = str(pathlib.Path(d) / "tools, one.json")
        assert run(sample.make(), *SIGNED, "--save", f)[0] == 1
        assert len(json.load(open(f))["tools"]) == 2
        code, out = run(sample.make(good=True), *SIGNED, "--against", f)
        assert code == 1 and "BREAKS search_orders: query takes at most 200" in out and "2 breaking changes" in out, out
        code, out = run(sample.make(good=True), *SIGNED, "--save", f)
        assert code == 2 and "exists already" in out, out


def test_changes_between_lists():
    def t(props, need=(), **more):
        return [{"name": "a", "inputSchema": {"properties": props, "required": list(need)}, **more}]
    s = {"type": "string"}
    kinds = lambda x, y: [(b, text.split(": ", 1)[1]) for b, text in probe.changes(x, y)]
    assert kinds(t({"q": s}), t({"q": s})) == []
    assert kinds(t({"q": s}), t({"q": s, "z": s})) == [(False, "new input z")]
    assert kinds(t({"q": s}), t({"q": s, "z": s}, ["z"])) == [(True, "new input z, required")]
    assert kinds(t({"q": s}), t({})) == [(True, "input q is gone")]
    assert kinds(t({"q": {"enum": ["1,234.50", "b"]}}), t({"q": {"enum": ["b"]}})) == [(True, "q no longer takes 1,234.50")]
    assert probe.changes(t({}), []) == [(True, "a: gone")]
    assert probe.changes([], t({})) == [(False, "a: new tool")]


def test_bad_addresses_and_files():
    for bad in ("your-app.example/mcp", "http://your-app.example/mcp", "https://your-app.example/mcp?key=1", "ftp://x/y"):
        code, out = call(bad)
        assert code == 2 and "NOT CHECKED" in out, out
    assert call("http://127.0.0.1:9/mcp")[0] == 2  # nobody listens there
    assert call("http://127.0.0.1:9/mcp", "--token-env", "NOT_SET_ANYWHERE")[0] == 2
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d) / "x.json"
        for text in ("", "[]", '{"other": 1}'):
            f.write_text(text)
            assert call("http://127.0.0.1:9/mcp", "--against", str(f))[0] == 2, text


def test_a_plain_website_and_a_redirect_are_not_a_server():
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            self.do_POST()

        def do_POST(self):
            self.send_response(302 if self.server.move else 200)
            self.send_header("Location", "https://elsewhere.example/")
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<!doctype html><p>Hello, world</p>")
    for move in (False, True):
        srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
        srv.move = move
        code, out = run(srv)
        assert code == 1 and "neither 2026-07-28" in out and "Tools\n  NOT CHECKED" in out, out
