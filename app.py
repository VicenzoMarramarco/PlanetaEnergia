from __future__ import annotations

import http.server
import os
import socketserver
import webbrowser


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def copyfile(self, source, outputfile):
        try:
            return super().copyfile(source, outputfile)
        except (ConnectionAbortedError, ConnectionResetError, BrokenPipeError):
            return

    def log_message(self, format, *args):
        # Mantém o terminal limpo (evita log a cada GET)
        return


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)

    port = int(os.environ.get("PORT", "8000"))
    handler = QuietHandler

    with socketserver.ThreadingTCPServer(("127.0.0.1", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/index.html"
        print(f"Servindo {base_dir}")
        print(f"Abra: {url}")

        try:
            webbrowser.open(url)
        except Exception:
            pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nEncerrando...")


if __name__ == "__main__":
    main()
