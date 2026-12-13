import os
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).with_name('index.html').read_text(encoding='utf-8')

def link(name):
    value = os.getenv(name, '').strip()
    try:
        parts = urlsplit(value)
        if parts.scheme == 'https' and parts.hostname and not parts.username and not parts.password and not any(c.isspace() for c in value):
            return '<a class="launch" href="' + escape(value, quote=True) + '">الدخول إلى النظام <span aria-hidden="true">←</span></a>'
    except ValueError:
        pass
    return '<span class="launch disabled">لم يتم ضبط رابط النظام</span>'

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/health':
            self.respond(200, b'ok', 'text/plain; charset=utf-8')
        elif path == '/':
            content = TEMPLATE.replace('<!--CLAIMS_LINK-->', link('CLAIMS_URL')).replace('<!--CONTRACTS_LINK-->', link('CONTRACTS_URL'))
            self.respond(200, content.encode('utf-8'), 'text/html; charset=utf-8')
        else:
            self.respond(404, b'Not found', 'text/plain; charset=utf-8')
    def respond(self, status, data, mime):
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.end_headers()
        self.wfile.write(data)

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '8080'))), Handler).serve_forever()
