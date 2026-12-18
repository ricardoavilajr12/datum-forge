"""Exercise real dsh with a loopback streaming model fixture."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from threading import Thread
from bridge import propose

expected = '{"holes":[[35,40,20],[85,40,20]]}'
seen = []


class Mock(BaseHTTPRequestHandler):
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((self.path, data["model"]))
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for delta, reason in [({"role":"assistant","content":expected}, None), ({}, "stop")]:
            event = dict(id="test", object="chat.completion.chunk", created=1, model="fixture",
                         choices=[dict(index=0, delta=delta, finish_reason=reason)])
            self.wfile.write(("data: " + json.dumps(event) + "\n\n").encode())
        self.wfile.write(b"data: [DONE]\n\n")


with HTTPServer(("127.0.0.1", 0), Mock) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    try:
        result = propose([{"role":"user","content":"Return plate JSON"}],
                         "fixture", server.server_port)
        assert seen == [("/v1/chat/completions","fixture")], seen
        assert json.loads(result) == json.loads(expected), result
        print("PASS: dsh -> local fixture -> plate JSON")
    finally:
        server.shutdown()
