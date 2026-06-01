#!/usr/bin/env python3
"""HTTP Server - Simple Python file server with directory listing."""

import http.server
import socketserver
import os
import urllib.parse
from datetime import datetime


class CustomHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP handler with directory listing."""
    
    def do_GET(self):
        """Handle GET requests."""
        path = self.translate_path(self.path)
        
        if os.path.isdir(path):
            self.list_directory(path)
        else:
            super().do_GET()
    
    def list_directory(self, path):
        """Generate a styled directory listing."""
        try:
            files = os.listdir(path)
        except OSError:
            self.send_error(404, "No permission to list directory")
            return
        
        files.sort(key=lambda x: (not os.path.isdir(os.path.join(path, x)), x.lower()))
        
        display_path = urllib.parse.unquote(self.path)
        
        html = "<!DOCTYPE html><html><head><title>Index of " + display_path + "</title>"
        html += "<style>"
        html += "body{font-family:monospace;margin:20px;}"
        html += "h1{font-size:18px;}"
        html += "table{border-collapse:collapse;width:100%;}"
        html += "th{text-align:left;padding:5px;border-bottom:1px solid #ccc;}"
        html += "td{padding:5px;}"
        html += "a{text-decoration:none;}"
        html += "a:hover{text-decoration:underline;}"
        html += ".dir{color:#0066cc;}"
        html += ".file{color:#333;}"
        html += "</style></head><body>"
        html += "<h1>Index of " + display_path + "</h1><table>"
        html += "<tr><th>Name</th><th>Size</th><th>Modified</th></tr>"
        
        if self.path != '/':
            html += '<tr><td><a href="../">../</a></td><td>-</td><td>-</td></tr>'
        
        for name in files:
            if name.startswith('.'):
                continue
            
            full_path = os.path.join(path, name)
            is_dir = os.path.isdir(full_path)
            display_name = name + '/' if is_dir else name
            
            if is_dir:
                size = '-'
            else:
                size = self.format_size(os.path.getsize(full_path))
            
            mtime = datetime.fromtimestamp(os.path.getmtime(full_path)).strftime('%Y-%m-%d %H:%M')
            css_class = 'dir' if is_dir else 'file'
            
            html += '<tr><td><a href="' + urllib.parse.quote(name) + '" class="' + css_class + '">' + display_name + '</a></td>'
            html += '<td>' + size + '</td><td>' + mtime + '</td></tr>'
        
        html += '</table><hr><p>Python HTTP Server</p></body></html>'
        
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(html)))
        self.end_headers()
        self.wfile.write(html.encode())
    
    def format_size(self, size):
        """Format file size in human-readable form."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    
    def log_message(self, format, *args):
        """Log requests with timestamp."""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {self.address_string()} - {format % args}")


def run_server(port=8000, directory="."):
    """Run the HTTP server."""
    os.chdir(directory)
    
    with socketserver.TCPServer(("", port), CustomHandler) as httpd:
        print(f"Serving at http://localhost:{port}/")
        print(f"Directory: {os.path.abspath(directory)}")
        print("Press Ctrl+C to stop")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Simple HTTP file server")
    parser.add_argument("-p", "--port", type=int, default=8000, help="Port number")
    parser.add_argument("-d", "--directory", default=".", help="Directory to serve")
    args = parser.parse_args()
    
    run_server(port=args.port, directory=args.directory)
