"""Serve the site locally the way GitHub Pages does (/support -> support.html, unknown paths -> 404.html).

Usage: python3 tools/serve.py [port]   (default 8765)
"""
import functools, http.server, os, pathlib, sys

ROOT = str(pathlib.Path(__file__).resolve().parents[1])


class Handler(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = self.path.split("?")[0].split("#")[0]
        if path != "/" and "." not in os.path.basename(path) and os.path.exists(ROOT + path + ".html"):
            self.path = path + ".html"
        elif not os.path.exists(ROOT + path):
            self.path = "/404.html"
        return super().send_head()


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=ROOT)).serve_forever()
