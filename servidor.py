from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse

class Server(BaseHTTPRequestHandler):

    def do_GET(self):
        query = urllib.parse.urlparse(self.path).query
        params = urllib.parse.parse_qs(query)

        if "a" in params and "b" in params:
            a = int(params["a"][0])
            b = int(params["b"][0])
            resultado = a + b
            mensaje = f"Resultado: {resultado}"
        else:
            mensaje = "Use ?a=numero&b=numero"

        self.send_response(200)
        self.send_header("Content-type","text/plain")
        self.end_headers()
        self.wfile.write(mensaje.encode())

server = HTTPServer(("0.0.0.0", 80), Server)

print("Servidor corriendo...")
server.serve_forever()
