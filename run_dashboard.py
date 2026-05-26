import http.server
import socketserver
import webbrowser
import threading
import time

PORT = 8000

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        # Suppress request logging to keep console clean
        pass

def start_server():
    Handler = MyHandler
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving dashboard at http://localhost:{PORT}/sales_dashboard.html")
        httpd.serve_forever()

if __name__ == "__main__":
    # Start server in a daemon thread
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    
    # Wait a moment for server to spin up
    time.sleep(1)
    
    # Try to open the browser automatically
    try:
        webbrowser.open(f"http://localhost:{PORT}/sales_dashboard.html")
        print("Opened sales dashboard in your browser!")
    except Exception as e:
        print(f"Could not open browser automatically: {e}")
        print(f"Please open http://localhost:{PORT}/sales_dashboard.html manually in your web browser.")
    
    # Keep the main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping server.")
