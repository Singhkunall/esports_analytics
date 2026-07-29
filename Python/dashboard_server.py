"""
===============================================================================
E-sports Analytics Web Dashboard Server (dashboard_server.py)
-------------------------------------------------------------------------------
Launches a local HTTP server serving the interactive web dashboard interface.
Access the web dashboard at: http://localhost:8000
===============================================================================
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

PORT = 8000
BASE_DIR = Path(__file__).resolve().parent.parent
DASHBOARD_DIR = BASE_DIR / "Dashboard"

class DashboardHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DASHBOARD_DIR), **kwargs)

def start_server():
    os.chdir(DASHBOARD_DIR)
    handler = DashboardHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print("=" * 70)
        print(f"ESPORTS ANALYTICS INTERACTIVE WEB DASHBOARD IS RUNNING")
        print(f"URL: http://localhost:{PORT}")
        print(f"Press Ctrl+C in terminal to stop server.")
        print("=" * 70)
        
        # Try to open in default web browser automatically
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except Exception:
            pass
            
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    start_server()
