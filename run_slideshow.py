#!/usr/bin/env python3
"""Launch the NakshaAI cinematic interactive slideshow.

Usage:
    python run_slideshow.py
    python run_slideshow.py --port 9000
"""
from __future__ import annotations

import argparse
import http.server
import os
import socketserver
import threading
import time
import webbrowser
from pathlib import Path


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A003
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the NakshaAI interactive slideshow")
    parser.add_argument("--port", type=int, default=9000, help="Local web server port")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    os.chdir(root)

    url = f"http://localhost:{args.port}/index.html"
    handler = QuietHandler

    try:
        with socketserver.TCPServer(("", args.port), handler) as httpd:
            print(f"NakshaAI cinematic slideshow is running at {url}")
            print("Use arrow keys, thumbnails, Fullscreen, and Presenter Notes during the meeting.")
            threading.Thread(target=lambda: (time.sleep(0.6), webbrowser.open(url)), daemon=True).start()
            httpd.serve_forever()
    except OSError as exc:
        print(f"Could not start server on port {args.port}: {exc}")
        print("Try another port, for example: python run_slideshow.py --port 9000")


if __name__ == "__main__":
    main()
