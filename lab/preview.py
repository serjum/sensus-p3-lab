"""Serve only generated static files on 127.0.0.1; never a whole directory."""
import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

NAMES = ("index.html", "dashboard.html", "probe.html", "missing.html", "stale.html")


def handler_class(root):
    pages = {}
    for name in NAMES:
        path = root / name
        if not path.is_file() or path.is_symlink() or path.stat().st_size > 32768:
            raise ValueError("Expected generated lab pages")
        pages["/" + name] = path.read_bytes()
    pages["/"] = pages["/index.html"]
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in pages:
                self.send_error(404)
                return
            data = pages[self.path]
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=US-ASCII")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_):
            pass  # no request logs or identifiers
    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error("Use a non-privileged port")
    if args.root.is_symlink():
        parser.error("Output folder must not be a symlink")
    with HTTPServer(("127.0.0.1", args.port), handler_class(args.root)) as server:
        print(f"Desktop preview: http://127.0.0.1:{args.port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
