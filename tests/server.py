"""Servidor local que imita a Vercel para os testes: cleanUrls, cabeçalhos do vercel.json e 404.html.
Uso: python3 tests/server.py [porta]"""
import functools, http.server, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "vercel.json")))
def headers_for(path):
    out = []
    for rule in CFG["headers"]:
        if re.fullmatch(rule["source"].replace("(.*)", ".*"), path):
            out += [(h["key"], h["value"]) for h in rule["headers"]]
    return out
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_head(self):
        path = self.path.split("?")[0].split("#")[0]
        fs = os.path.join(ROOT, path.lstrip("/"))
        if path != "/" and not os.path.exists(fs) and os.path.exists(fs + ".html"):
            self.path = path + ".html"
        elif path != "/" and not os.path.exists(fs):
            body = open(os.path.join(ROOT, "404.html"), "rb").read()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers()
            self.wfile.write(body); return None
        return super().send_head()
    def end_headers(self):
        for k, v in headers_for(self.path.split("?")[0]): self.send_header(k, v)
        super().end_headers()
def serve(port):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(H, directory=ROOT))
    return srv
if __name__ == "__main__":
    serve(int(sys.argv[1]) if len(sys.argv) > 1 else 8930).serve_forever()
