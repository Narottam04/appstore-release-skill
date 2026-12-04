"""Tiny local receiver: lets the browser collector save its JSON straight into
a folder, without Chrome's download prompt or "multiple downloads" block.

Usage:
  py -I x_receiver.py <output.json> [port]      (default port 8765)

Then, in the X tab, the collector (or Claude) navigates to
  http://127.0.0.1:<port>/receive#<url-encoded JSON>
The page posts the data back to this server, which writes <output.json>
and exits. Listens on 127.0.0.1 only.
"""
import http.server
import json
import sys
import threading

OUT = sys.argv[1] if len(sys.argv) > 1 else "received.json"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8765

PAGE = b"""<!doctype html><meta charset="utf-8"><title>x receiver</title>
<body style="font:16px system-ui;padding:2em"><p id="s">Saving...</p><script>
const data = decodeURIComponent(location.hash.slice(1));
fetch('/save', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: data})
  .then(r => r.text()).then(t => { document.getElementById('s').textContent = t; history.replaceState(null, '', '/done'); })
  .catch(e => { document.getElementById('s').textContent = 'Failed: ' + e; });
</script>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE if self.path.startswith("/receive") else b"x receiver is running")

    def do_POST(self):
        if self.path != "/save":
            self.send_error(404)
            return
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        data = json.loads(body.decode("utf-8"))
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        msg = f"Saved {len(body)} bytes to {OUT}"
        print(msg, flush=True)
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(msg.encode("utf-8") + b". You can close this tab.")
        threading.Thread(target=self.server.shutdown, daemon=True).start()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Waiting on http://127.0.0.1:{PORT}/receive ... (writes {OUT})", flush=True)
    srv.serve_forever()
