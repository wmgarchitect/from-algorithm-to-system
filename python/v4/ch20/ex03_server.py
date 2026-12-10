import json
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

from tributary import tributary_areas


def respond(payload):
    """The service's work, once the request has been checked."""
    slab = payload["slab"]
    areas = tributary_areas(
        payload["columns"],
        slab["width"],
        slab["depth"],
        payload.get("cell", 0.25),
    )
    return {"areas": [round(a, 3) for a in areas]}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(size).decode("utf-8")
        status, out = 200, respond(json.loads(body))
        data = json.dumps(out, allow_nan=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):  # keep the example's output quiet
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)  # port 0: any free
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/tributary"

request = {
    "columns": [[0, 0], [6, 0], [0, 6], [6, 6]],
    "slab": {"width": 6, "depth": 6},
    "cell": 0.5,
}
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
req = urllib.request.Request(
    url,
    data=json.dumps(request).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
with opener.open(req) as reply:
    print(reply.status, reply.headers["Content-Type"])
    print(reply.read().decode("utf-8"))
server.shutdown()
