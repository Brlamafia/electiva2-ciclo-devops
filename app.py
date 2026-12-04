import os
from http.server import BaseHTTPRequestHandler, HTTPServer


PAGE = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Hola Mundo | DevOps</title>
  <style>
    body {
      min-height: 100vh;
      margin: 0;
      display: grid;
      place-items: center;
      font-family: system-ui, sans-serif;
      color: #e2e8f0;
      background: #0f172a;
    }
    main {
      padding: 3rem;
      text-align: center;
      border: 1px solid #334155;
      border-radius: 1rem;
      background: #1e293b;
    }
    h1 { color: #38bdf8; }
  </style>
</head>
<body>
  <main>
    <h1>¡Hola, mundo!</h1>
    <p>Aplicación web ejecutándose dentro de un contenedor Docker.</p>
  </main>
</body>
</html>
"""


def build_response(path):
    """Devuelve el contenido y el tipo de respuesta para cada ruta."""
    if path == "/health":
        return b'{"status":"ok"}', "application/json"

    return PAGE.encode("utf-8"), "text/html; charset=utf-8"


class WebHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        content, content_type = build_response(self.path)

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    server = HTTPServer(("0.0.0.0", port), WebHandler)
    print(f"Servidor disponible en el puerto {port}")
    server.serve_forever()
