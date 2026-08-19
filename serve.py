import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

if __name__ == '__main__':
    os.chdir(DIRECTORY)
    # Check if port is available, or fallback to another if occupied
    try:
        httpd = ReusableTCPServer(("", PORT), NoCacheHandler)
    except OSError:
        PORT = 8081
        httpd = ReusableTCPServer(("", PORT), NoCacheHandler)
        
    url = f"http://localhost:{PORT}"
    print("=======================================================")
    print(f" Serving live at: {url} (Cache-Control: Disabled)")
    print(f" Directory: {DIRECTORY}")
    print(" Press Ctrl+C in this terminal to stop.")
    print("=======================================================")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        httpd.server_close()
        sys.exit(0)
