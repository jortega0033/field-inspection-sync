from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


STATIC = Path(__file__).with_name("static")
ASSETS = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/tokens.css": ("tokens.css", "text/css; charset=utf-8"),
    "/scaffold.css": ("scaffold.css", "text/css; charset=utf-8"),
}


class ScaffoldHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_body(b'{"status":"scaffold"}\n', "application/json")
            return

        asset = ASSETS.get(self.path)
        if asset is None:
            self.send_error(404)
            return

        filename, content_type = asset
        self.send_body((STATIC / filename).read_bytes(), content_type)

    def send_body(self, body, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'self'; base-uri 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)


def make_server(port):
    return ThreadingHTTPServer(("127.0.0.1", port), ScaffoldHandler)
