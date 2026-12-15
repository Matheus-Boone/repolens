"""Run the RepoLens PWA locally, exposing only its packaged assets."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
PUBLIC = {
    '/', '/index.html', '/repolens.html', '/sw.js', '/manifest.webmanifest',
    '/icon-192.png', '/icon-512.png', '/vendor/chart.umd.js',
    '/vendor/plus-jakarta-sans.woff2', '/vendor/jetbrains-mono.woff2',
    '/roadmap.manifest.json', '/examples/ROADMAP.md', '/examples/ROADMAP_API.md',
}


class AppHandler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      '.webmanifest': 'application/manifest+json'}

    def send_head(self):
        if urlsplit(self.path).path not in PUBLIC:
            self.send_error(404)
            return None
        return super().send_head()


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8765), partial(AppHandler, directory=ROOT)) as server:
        print('RepoLens em http://127.0.0.1:8765/repolens.html', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
