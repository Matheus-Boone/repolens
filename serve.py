"""Local RepoLens server. Only packaged assets are public."""
import argparse
import errno
import http.client
import json
import os
import socket
import sys
import webbrowser
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import history as repolens_history

ROOT = Path(__file__).resolve().parent
HOST = '127.0.0.1'
DEFAULT_PORT = 8765
CONFIG = Path(os.environ.get('LOCALAPPDATA') or Path.home() / '.config') / 'RepoLens'
PORT_FILE = CONFIG / 'port.txt'
PUBLIC = {
    '/', '/index.html', '/repolens.html', '/sw.js', '/manifest.webmanifest',
    '/icon-192.png', '/icon-512.png', '/vendor/chart.umd.js',
    '/vendor/plus-jakarta-sans.woff2', '/vendor/jetbrains-mono.woff2',
    '/roadmap.manifest.json', '/roadmap.history.json', '/examples/ROADMAP.md', '/examples/ROADMAP_API.md', '/examples/roadmap.history.json',
}


class AppHandler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      '.webmanifest': 'application/manifest+json'}

    def log_message(self, *args):
        if sys.stderr is not None:
            super().log_message(*args)

    def send_json(self, code, payload):
        body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path == '/api/git':
            params = parse_qs(parsed.query)
            raw_repo = (params.get('repo') or [''])[0].strip()
            target = Path(raw_repo).resolve() if raw_repo else ROOT
            if not target.is_dir():
                self.send_json(400, {'error': f'Diretório não encontrado: {target}'})
                return
            try:
                _, _, payload, _, _ = repolens_history.build_history_payload(target)
                self.send_json(200, payload)
            except Exception as err:
                self.send_json(400, {'error': str(err)})
            return
        super().do_GET()

    def send_head(self):
        path = urlsplit(self.path).path
        if path == '/.well-known/repolens':
            self.send_response(204)
            self.send_header('X-RepoLens', 'local-server')
            self.end_headers()
            return None
        if path not in PUBLIC:
            self.send_error(404)
            return None
        return super().send_head()


class LocalServer(ThreadingHTTPServer):
    allow_reuse_address = os.name != 'nt'

    def server_bind(self):
        if os.name == 'nt':
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


@contextmanager
def startup_lock():
    # Serialize simultaneous launches until a listening socket and port are saved.
    CONFIG.mkdir(parents=True, exist_ok=True)
    with (CONFIG / 'startup.lock').open('a+b') as lock:
        if os.name == 'nt':
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def is_repolens(port):
    conn = http.client.HTTPConnection(HOST, port, timeout=1)
    try:
        conn.request('HEAD', '/.well-known/repolens')
        response = conn.getresponse()
        return response.status == 204 and response.getheader('X-RepoLens') == 'local-server'
    except (OSError, http.client.HTTPException):
        return False
    finally:
        conn.close()


def parse_port(value):
    if not value.isascii() or not value.isdigit() or not 1 <= int(value) <= 65535:
        raise ValueError('Porta inválida. Use um número de 1 a 65535 com --port.')
    return int(value)


def start_server(requested=None):
    handler = partial(AppHandler, directory=ROOT)
    with startup_lock():
        first_run = requested is None and not PORT_FILE.exists()
        port = requested or (DEFAULT_PORT if first_run else parse_port(PORT_FILE.read_text().strip()))
        try:
            server = LocalServer((HOST, port), handler)
        except OSError as error:
            if error.errno not in (errno.EADDRINUSE, errno.EACCES):
                raise
            if is_repolens(port):
                server = None
            elif not first_run:
                raise RuntimeError(
                    f'Porta {port} indisponível. Feche o aplicativo que está usando a porta '
                    'e tente novamente. Para mudar de endereço, use python serve.py --port 8877. '
                    'Outra porta terá uma biblioteca separada no navegador.'
                ) from error
            else:
                # Bind directly to an OS-assigned port to avoid a race.
                server = LocalServer((HOST, 0), handler)

        if server:
            port = server.server_port
        try:
            temp = PORT_FILE.with_suffix('.tmp')
            temp.write_text(str(port), encoding='ascii')
            temp.replace(PORT_FILE)
        except OSError:
            if server:
                server.server_close()
            raise
        return server, port


def run(requested=None, open_browser=False):
    server, port = start_server(requested)
    url = f'http://{HOST}:{port}/repolens.html'
    try:
        if sys.stdout is not None:
            status = 'iniciado' if server else 'já está em execução'
            print(f'RepoLens {status} em {url}', flush=True)
        if open_browser:
            webbrowser.open(url)
        if server:
            server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        if server:
            server.server_close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Servidor local do RepoLens')
    parser.add_argument('--port', help='Definir e salvar a porta local')
    args = parser.parse_args()
    try:
        run(parse_port(args.port) if args.port is not None else None)
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(str(error))
