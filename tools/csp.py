#!/usr/bin/env python3
"""Écrit la Content-Security-Policy dans les pages, avec l'empreinte de chaque script intégré.
À relancer après toute modification d'un <script> (tools/build_ar.py le lance tout seul)."""
import re, hashlib, base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
SB = re.search(r"https://[a-z0-9]+\.supabase\.co", (root/'config.js').read_text(encoding='utf-8')).group(0)
for name in ('index.html', 'ar.html', 'admin.html'):
    f = root/name
    s = f.read_text(encoding='utf-8').replace('\r\n', '\n')
    hashes = []
    for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', s, re.S):
        if 'src=' in attrs or 'ld+json' in attrs or not body:
            continue
        hashes.append("'sha256-%s'" % base64.b64encode(hashlib.sha256(body.encode()).digest()).decode())
    csp = '; '.join([
        "default-src 'self'",
        "script-src 'self' " + ' '.join(hashes),
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
        "font-src https://fonts.gstatic.com",
        "img-src 'self' data: blob: " + SB,
        "connect-src 'self' " + SB,
        "object-src 'none'", "frame-src 'none'", "base-uri 'self'", "form-action 'self'",
        "upgrade-insecure-requests"])
    tags = ('<meta http-equiv="Content-Security-Policy" content="%s">\n'
            '<meta name="referrer" content="strict-origin-when-cross-origin">') % csp
    s = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n<meta name="referrer"[^>]*>\n', '', s)
    s = s.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + tags + '\n', 1)
    f.write_text(s, encoding='utf-8')
    print(name, ': CSP écrite,', len(hashes), 'script(s)')
