from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, unquote


ROOT = Path(__file__).resolve().parent


class CleanUrlHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        parsed = urlsplit(path)
        relative = unquote(parsed.path).lstrip("/")
        if not relative:
            relative = "index.html"
        elif not Path(relative).suffix:
            html_path = ROOT / (relative + ".html")
            if html_path.is_file():
                relative = relative + ".html"
        return str(ROOT / relative)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8080), CleanUrlHandler)
    print("LDS Games running at http://localhost:8080")
    server.serve_forever()
