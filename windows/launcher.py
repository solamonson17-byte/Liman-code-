import os
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import webview


def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def main():
    base_path = resource_path(".")
    page = os.path.join(base_path, "windows", "Liman_Code_Windows.html")
    if not os.path.isfile(page):
        raise FileNotFoundError("Não foi possível localizar a interface do Liman Code.")

    # Servir a interface em localhost evita abrir módulos JavaScript como file://.
    # Isso permite que o SDK do Appwrite carregue e que a autenticação funcione.
    handler = partial(SimpleHTTPRequestHandler, directory=base_path)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    port = server.server_address[1]
    url = f"http://localhost:{port}/windows/Liman_Code_Windows.html"
    try:
        webview.create_window(
            "Liman Code",
            url=url,
            width=1200,
            height=780,
            min_size=(900, 600),
            background_color="#080611",
        )
        webview.start()
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
