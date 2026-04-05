from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type","text/html")
        self.end_headers()
        self.wfile.write(b"Hola desde AWS!")

server = HTTPServer(("0.0.0.0", 80), Handler)
print("Servidor corriendo...")
server.serve_forever()
