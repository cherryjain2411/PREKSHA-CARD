"""
Preksha's 28th Birthday Card — a tiny web server.

Run locally:
    pip install -r requirements.txt
    python app.py
    # then open http://localhost:5000

Deploy (to get a public, shareable link) with gunicorn:
    gunicorn app:app
See README.md for free one-click hosting steps.
"""
import os
from pathlib import Path
from flask import Flask, Response

app = Flask(__name__)

# Load the fully self-contained card (photos, videos, music all embedded) once at startup.
CARD_HTML = (Path(__file__).parent / "card.html").read_text(encoding="utf-8")


@app.route("/")
def card():
    # Serve the card as a normal web page.
    return Response(CARD_HTML, mimetype="text/html; charset=utf-8")


@app.route("/healthz")
def healthz():
    # Simple health check some hosts ping.
    return "ok", 200


if __name__ == "__main__":
    # Hosts set the PORT env var; default to 5000 for local runs.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
