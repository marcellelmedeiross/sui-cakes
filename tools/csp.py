#!/usr/bin/env python3
"""Recalcula a Content-Security-Policy do vercel.json a partir dos <script> inline do index.html.
Rode depois de qualquer mudança no JavaScript do site:  python3 tools/csp.py"""
import base64, hashlib, json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hashes = []
for page in ["index.html", "privacidade.html", "condicoes.html", "404.html"]:
    p = os.path.join(root, page)
    if not os.path.exists(p): continue
    html = open(p, encoding="utf-8").read()
    if re.search(r"\son[a-z]+\s*=", re.sub(r"<script[\s\S]*?</script>", "", html), re.I):
        sys.exit(f"{page}: atributo on* inline encontrado; a CSP bloquearia")
    for attrs, body in re.findall(r"<script([^>]*)>([\s\S]*?)</script>", html):
        if "src=" in attrs or "application/ld+json" in attrs: continue
        h = "'sha256-" + base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode() + "'"
        if h not in hashes: hashes.append(h)
csp = "; ".join([
    "default-src 'self'",
    "script-src 'self' " + " ".join(hashes),
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' data: blob:",
    "media-src 'self' blob:",
    "font-src 'self'",
    "connect-src 'self' https://fbauwszfgaqjpoqqzizy.supabase.co",
    "frame-ancestors 'none'",
    "base-uri 'self'",
    "object-src 'none'",
    "form-action 'self'",
    "upgrade-insecure-requests",
])
vj = os.path.join(root, "vercel.json")
cfg = json.load(open(vj))
for rule in cfg["headers"]:
    if rule["source"] == "/(.*)":
        rule["headers"] = [h for h in rule["headers"] if h["key"] != "Content-Security-Policy"]
        rule["headers"].append({"key": "Content-Security-Policy", "value": csp})
json.dump(cfg, open(vj, "w"), indent=2, ensure_ascii=False); open(vj, "a").write("\n")
print(f"{len(hashes)} scripts inline com hash; CSP gravada em vercel.json")
