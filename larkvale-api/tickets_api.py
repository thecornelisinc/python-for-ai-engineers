# (c) 2026 Thecornelis Inc. You may use, change and share this file for learning,
# including in your own public GitHub repository. Provided as is, without warranty.
# For practice only: not a secure or production server.
# Larkvale practice tickets API - a tiny web API that runs on your own computer.
# Python for AI Engineers, Thecornelis Training. Larkvale and its customers are made up.
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEY = "example-not-a-real-key"    # a practice key; a real API keeps its keys secret
NEW_TICKETS = [
    {"id": 51, "customer": "Rosa Delgado", "subject": "Late parcel",
     "message": "My delivery is a week late."},
    {"id": 52, "customer": "Kofi Asante", "subject": "Money back",
     "message": "When will my refund arrive?"},
    {"id": 53, "customer": "Aiko Tanaka", "subject": "Sunday",
     "message": "Are you open on Sunday afternoon?"},
]


class TicketsAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("X-API-Key") != API_KEY:
            self.send_json(401, {"error": "missing or wrong API key"})
        elif self.path == "/tickets/new":
            self.send_json(200, NEW_TICKETS)
        else:
            self.send_json(404, {"error": "not found"})

    def send_json(self, status, body):
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        pass    # keep the terminal quiet


print("Larkvale practice API on http://127.0.0.1:8000 - press Ctrl+C to stop")
HTTPServer(("127.0.0.1", 8000), TicketsAPI).serve_forever()
