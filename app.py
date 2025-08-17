from http.server import SimpleHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 8000

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>Hello, World! This is Python Web Server in Docker.</h1>")
        else:
            super().do_GET()

if __name__ == "__main__":
    with HTTPServer((HOST, PORT), MyHandler) as server:
        print(f"Server running on http://{HOST}:{PORT}")
        server.serve_forever()

