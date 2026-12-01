import importlib.util
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

pytest.importorskip("playwright")

spec = importlib.util.spec_from_file_location("capture", Path(__file__).resolve().parents[1] / "capture_templates.py")
capture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(capture)

LISTING = """<html><body style="font-family: Georgia; background:#111; color:#eee">
<img alt="Preview for Alpha Page" src="data:," width="200" height="100" onclick="location.href='alpha.html'">
<img alt="Preview for Beta Page" src="data:," width="200" height="100" onclick="window.open('beta.html')">
<img alt="Preview for Gamma Modal" src="data:," width="200" height="100"
     onclick="document.getElementById('m').style.display='block'">
<div id="m" style="display:none">Gamma modal content</div></body></html>"""


@pytest.fixture
def site(tmp_path):
    root = tmp_path / "site"
    root.mkdir()
    (root / "index.html").write_text(LISTING)
    for name in ("alpha", "beta"):
        (root / f"{name}.html").write_text(f"<html><title>{name}</title><body style='font-family: Arial; color:#f00'><h1>{name}</h1></body></html>")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_port}"
    srv.shutdown()


def test_listing_capture_handles_navigation_new_page_and_modal(site, tmp_path):
    out = tmp_path / "out"
    try:
        capture.main(["--listing", f"{site}/index.html", "--top", "3", "--out", str(out)])
    except Exception as e:  # no Chromium on this machine
        if "Executable doesn't exist" in str(e):
            pytest.skip("Chromium not installed")
        raise
    done = json.loads((out / "capture.json").read_text())
    assert [d["opened_as"] for d in done] == ["navigation", "new page", "modal"]
    assert done[0]["url"].endswith("alpha.html") and done[0]["fonts"][0] == "Arial"
    assert (out / "01-alpha-page-mobile.png").exists()
    assert (out / "02-beta-page-desktop.png").exists()
    assert not (out / "03-gamma-modal-mobile.png").exists()


def test_slug():
    assert capture.slug("Invoicely: Invoicing Landing Page!") == "invoicely-invoicing-landing-page"
