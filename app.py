import sys
import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse

# Import LandslidePredictor from main.py
from main import LandslidePredictor

# Initialize engine instance
predictor = LandslidePredictor()


# 1. Define Request Handler FIRST
class RiskAnalysisHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status_code=200):
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(200)

    def do_GET(self):
        if urlparse(self.path).path == '/api/health':
            self._set_headers(200)
            response = {"status": "ONLINE", "system": "LANDSAFE NER Predictor"}
            self.wfile.write(json.dumps(response).encode('utf-8'))

    def do_POST(self):
        if urlparse(self.path).path == '/api/analyze':
            content_len = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_len)
            data = json.loads(post_data.decode('utf-8')) if post_data else {}
            
            # Compute risk
            result = predictor.analyze_risk(data)
            
            self._set_headers(200)
            self.wfile.write(json.dumps(result, indent=2).encode('utf-8'))


# 2. Define Server Launcher AFTER Handler
def run_server(port=8000):
    httpd = HTTPServer(('', port), RiskAnalysisHandler)
    print(f"Server running at http://localhost:{port}/api/health")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()