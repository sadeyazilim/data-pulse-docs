"""Build or preview the Data Pulse user guide.

    python build.py            build every language into ./site
    python build.py serve      build, then serve ./site at http://127.0.0.1:8000
"""

import functools
import http.server
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
LANGUAGES = ("en", "tr")


def build() -> None:
    try:
        import mkdocs  # noqa: F401
    except ImportError:
        sys.exit(
            "MkDocs is not installed for this Python.\n"
            "Run:  python -m venv .venv\n"
            "      .venv\\Scripts\\python -m pip install -r requirements.txt\n"
            "Then: .venv\\Scripts\\python build.py serve"
        )
    if SITE.exists():
        shutil.rmtree(SITE)
    for lang in LANGUAGES:
        subprocess.run(
            [sys.executable, "-m", "mkdocs", "build", "--strict", "-f", str(ROOT / f"mkdocs.{lang}.yml")],
            check=True,
        )
    shutil.copyfile(ROOT / "landing" / "index.html", SITE / "index.html")
    print(f"Site built in {SITE}")


def serve(port: int = 8000) -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Serving http://127.0.0.1:{port}/  (Ctrl+C to stop)")
        server.serve_forever()


if __name__ == "__main__":
    build()
    if len(sys.argv) > 1 and sys.argv[1] == "serve":
        serve()
