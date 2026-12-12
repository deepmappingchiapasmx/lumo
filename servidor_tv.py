#!/usr/bin/env python3
"""
Servidor local para jugar Lumo desde el NAVEGADOR de la TV (alternativa a la app nativa).
Intenta usar el puerto 80 para que en la TV solo tengas que escribir la IP (sin :8080).
"""
import http.server, os, socket, socketserver, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1)); return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def log_message(self, *a):
        pass

socketserver.TCPServer.allow_reuse_address = True
puertos = [int(sys.argv[1])] if len(sys.argv) > 1 else [80, 8080]
httpd = None
for p in puertos:
    try:
        httpd = socketserver.ThreadingTCPServer(("0.0.0.0", p), Handler); port = p; break
    except OSError:
        continue
if not httpd:
    sys.exit("No pude abrir ningún puerto. ¿Ya hay otro servidor abierto?")

ip = ip_local()
url = "http://%s" % ip if port == 80 else "http://%s:%d" % (ip, port)
print("=" * 56)
print("  LUMO y el Reino de las Linternas")
print("  En este PC:  http://localhost" + ("" if port == 80 else ":%d" % port))
print("  En la TV:    " + url)
print("=" * 56)
print("Consejo: en el navegador de la TV guarda la dirección en Favoritos.")
print("Si la TV no conecta, permite Python en el Firewall de Windows (red privada).")
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServidor detenido.")
