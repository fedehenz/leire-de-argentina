"""Genera notas/<slug>.html: páginas livianas con vista previa (Open Graph)
para WhatsApp/Facebook/X que redirigen a la nota dentro del sitio."""
import re, sys, os, html as H

SITE = 'https://leiredeargentina.netlify.app/'
root = sys.argv[1]
src = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
os.makedirs(os.path.join(root, 'notas'), exist_ok=True)

def text(s):
    return H.unescape(re.sub(r'<[^>]+>', '', s)).strip()

n = 0
for m in re.finditer(r'<article class="post[^"]*" data-slug="([\w-]+)">(.*?)</article>', src, re.S):
    slug, block = m.groups()
    title = text(re.search(r'<h3>(.*?)</h3>', block, re.S).group(1))
    lead = text(re.search(r'</h3>\s*<p>(.*?)</p>', block, re.S).group(1))
    img = re.search(r'<img src="([^"]+)"', block).group(1)
    url = SITE + 'notas/' + slug + '.html'
    target = '../#nota/' + slug
    e = lambda s: H.escape(s, quote=True)
    page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Leire de Argentina</title>
<meta name="description" content="{e(lead)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="../img/logo-color.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Leire de Argentina">
<meta property="og:locale" content="es_AR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(lead)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(lead)}">
<meta name="twitter:image" content="{SITE}{img}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}");</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#7A1A21;color:#fff;font:18px system-ui,sans-serif;text-align:center;padding:24px;box-sizing:border-box}}a{{color:#F2C230}}</style>
</head>
<body>
<p>{e(title)}<br><a href="{target}">Leer la nota en Leire de Argentina</a></p>
</body>
</html>
'''
    open(os.path.join(root, 'notas', slug + '.html'), 'w', encoding='utf-8').write(page)
    n += 1
print(n, 'páginas')
