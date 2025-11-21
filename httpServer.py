import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from services.health_service import HealthService
import time
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class RequestHandler(BaseHTTPRequestHandler):
    def _send_json_response(self, status_code: int, data: Dict[str, Any]):
        self.send_response(status_code)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode('utf-8'))

    def do_GET(self):
        try:
            if self.path == '/api/v1/health':
                health_info = self.server.health_service.check_system_health()
                self._send_json_response(
                    200 if health_info["status"] == "up" else 503,
                    health_info
                )
            
            elif self.path == '/api/v1/health/kafka':
                health_info = self.server.health_service.check_kafka_health()
                self._send_json_response(
                    200 if health_info["status"] == "up" else 503,
                    health_info
                )
            
            else:
                self._send_json_response(404, {"error": "Not Found"})
        
        except Exception as e:
            logger.error(f"Error handling request: {e}", exc_info=True)
            self._send_json_response(500, {
                "error": "Internal Server Error",
                "message": str(e)
            })

class HealthCheckServer(HTTPServer):
    def __init__(self, server_address, RequestHandlerClass, health_service):
        super().__init__(server_address, RequestHandlerClass)
        self.health_service = health_service

def run_http_server(host='0.0.0.0', port=3001):
    start_time = time.time()
    health_service = HealthService(start_time)
    server_address = (host, port)
    
    try:
        httpd = HealthCheckServer(server_address, RequestHandler, health_service)
        logger.info(f"HTTP server running on {host}:{port}")
        httpd.serve_forever()
    except Exception as e:
        logger.error(f"Failed to start HTTP server: {e}", exc_info=True)
        raise