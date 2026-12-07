#!/usr/bin/env python3
"""Genera el sitio estático en ./dist a partir de config.json y ./content.
Uso:  python3 build.py
"""
import datetime, html, json, re, shutil, sys, hashlib
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from content import apuestas, prestamos, imc, alquiler, iva, irpf, volumen, iva2, site_pages  # noqa: E402

CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
SITE = CFG["site_url"].rstrip("/")
CFG["site_url"] = SITE
NAME = CFG["site_name"]
ADS = CFG["adsense_client"].strip()
if ADS and not re.fullmatch(r"ca-pub-\d{16}", ADS):
    sys.exit("adsense_client debe tener el formato ca-pub-0000000000000000")
UPDATED = CFG["updated"]
MONTHS = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
d = datetime.date.fromisoformat(UPDATED)
UPDATED_ES = f"{d.day} de {MONTHS[d.month-1]} de {d.year}"
DIST = ROOT / "dist"

CALCS = [m.PAGE for m in (irpf, iva, prestamos, imc, alquiler, iva2, volumen, apuestas)]
BY_KEY = {p["key"]: p for p in CALCS}
CATS = {"impuestos": ("Impuestos", "/impuestos/"), "finanzas": ("Finanzas", "/finanzas/"),
        "salud": ("Salud", None), "matematicas": ("Matemáticas", None)}
url_of = lambda key: f"/{BY_KEY[key]['slug']}/"
links = lambda s: re.sub(r"\{url:(\w+)\}", lambda m: url_of(m.group(1)), s)
esc = lambda s: html.escape(s, quote=True)
absu = lambda path: SITE + path

ver = hashlib.md5(b"".join(p.read_bytes() for p in sorted((ROOT / "static").rglob("*.*")))).hexdigest()[:8]


def jsonld(graph):
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return '<script type="application/ld+json">' + data.replace("</", "<\\/") + "</script>"


def breadcrumbs(items):
    """items: [(nombre, ruta|None)]"""
    lis = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' if u and i < len(items) - 1 else f'<li aria-current="page">{esc(n)}</li>'
                  for i, (n, u) in enumerate(items))
    nav = f'<nav class="crumbs" aria-label="Ruta de navegación"><ol>{lis}</ol></nav>'
    ld_items = []
    for i, (n, u) in enumerate(items):
        item = {"@type": "ListItem", "position": i + 1, "name": n}
        if SITE and u:
            item["item"] = absu(u)
        ld_items.append(item)
    return nav, {"@type": "BreadcrumbList", "itemListElement": ld_items}


def faq_block(faqs, title="Preguntas frecuentes"):
    body = "".join(f"<details><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>" for q, a in faqs)
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return f'<section class="faq"><h2>{title}</h2>{body}</section>', ld


def ad(slot):
    sid = CFG["ad_slots"].get(slot, "")
    if not (ADS and sid):
        return ""
    return (f'<div class="ad"><small>Publicidad</small><ins class="adsbygoogle" style="display:block" data-ad-client="{ADS}" data-ad-slot="{sid}" '
            'data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({});</script></div>')


def layout(path, title, description, content, graph, scripts=(), ads=False, robots="index,follow,max-image-preview:large", og="home"):
    head = [
        '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f"<title>{esc(title)}</title>", f'<meta name="description" content="{esc(description)}">',
        f'<meta name="robots" content="{robots}">',
    ]
    if SITE and path:
        head += [f'<link rel="canonical" href="{absu(path)}">', f'<meta property="og:url" content="{absu(path)}">',
                 f'<meta property="og:image" content="{absu(f"/og/{og}.png")}">', '<meta property="og:image:width" content="1200">',
                 '<meta property="og:image:height" content="630">', f'<meta name="twitter:image" content="{absu(f"/og/{og}.png")}">']
    head += [
        '<meta property="og:type" content="website">', '<meta property="og:locale" content="es_ES">',
        f'<meta property="og:site_name" content="{esc(NAME)}">', f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">', '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#13203a">', '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="icon" href="/favicon.ico" sizes="48x48">', '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">', f'<link rel="stylesheet" href="/assets/css/style.css?v={ver}">',
    ]
    if CFG.get("search_console") and path == "/":
        head.append(f'<meta name="google-site-verification" content="{esc(CFG["search_console"])}">')
    if ADS and ads:
        head.append(f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS}" crossorigin="anonymous"></script>')
    if graph:
        head.append(jsonld(graph))

    nav = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in [
        ("Impuestos", "/impuestos/"), ("Finanzas", "/finanzas/"), ("IMC", url_of("imc")), ("Volumen", url_of("volumen"))])
    foot_calcs = "".join(f'<li><a href="{url_of(p["key"])}">{esc(p["name"])}</a></li>' for p in CALCS)
    foot_info = "".join(f'<li><a href="/{p["slug"]}/">{p["name"]}</a></li>' for p in site_pages.info_pages(CFG))
    cookie = '<li><button type="button" id="cookie-settings">Configurar cookies</button></li>' if ADS else ""
    js = "".join(f'<script src="/assets/js/{s}.js?v={ver}" defer></script>' for s in ("site",) + tuple(scripts))
    return f'''<!doctype html>
<html lang="es">
<head>
{chr(10).join(head)}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top"><div class="wrap">
<a class="logo" href="/"><b aria-hidden="true">=</b>{NAME}</a>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav">Menú</button>
<nav id="nav" aria-label="Principal"><ul>{nav}</ul></nav>
</div></header>
<main id="contenido" class="wrap">
{content}
</main>
<footer><div class="wrap cols">
<div><h2>{NAME}</h2><p>Calculadoras gratis en español. Resultados orientativos que no sustituyen el consejo de un profesional.</p><p>© {d.year} {NAME}</p></div>
<div><h2>Calculadoras</h2><ul>{foot_calcs}</ul></div>
<div><h2>Información</h2><ul>{foot_info}{cookie}</ul></div>
</div></footer>
{js}
</body>
</html>
'''


def sidebar(current):
    lis = "".join(f'<li><a href="{url_of(p["key"])}"{" aria-current=page" if p["key"] == current else ""}>{esc(p["name"])}</a></li>' for p in CALCS)
    side_ad = ad("sidebar") if current and BY_KEY[current].get("ads", True) else ""
    return f'<aside class="side"><nav aria-label="Todas las calculadoras"><h2>Todas las calculadoras</h2><ul>{lis}</ul></nav>{side_ad}</aside>'


def calc_page(p):
    path = f"/{p['slug']}/"
    ads = p.get("ads", True)
    cat, cat_url = CATS[p["category"]]
    trail = [("Inicio", "/")] + ([(cat, cat_url)] if cat_url else []) + [(p["name"], path)]
    crumbs, crumbs_ld = breadcrumbs(trail)
    faq, faq_ld = faq_block(p["faqs"])
    app = {"@type": "WebApplication", "name": p["h1"], "description": p["description"], "inLanguage": "es",
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "dateModified": UPDATED}
    if SITE:
        app["url"] = absu(path)
    body = links(p["body"])
    if ads:
        heads = [m.start() for m in re.finditer("<h2", body)]
        if len(heads) > 1:
            body = body[:heads[1]] + ad("in_content") + body[heads[1]:]
    sources = ""
    if p["sources"]:
        sources = "<h2>Fuentes</h2><ul>" + "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in p["sources"]) + "</ul>"
    rel = "".join(f'<li><a href="{url_of(k)}">{esc(t)}</a></li>' for k, t in p["related"])
    content = f'''{crumbs}
<h1>{esc(p["h1"])}</h1>
<p class="lead">{esc(p["lead"])}</p>
<div class="layout"><div>
{links(p["calc"])}
<article class="prose">
{body}
{ad("bottom") if ads else ""}
{faq}
{sources}
<p class="meta">Actualizado el <time datetime="{UPDATED}">{UPDATED_ES}</time>. Consulta nuestra <a href="/metodologia/">metodología</a>.</p>
</article>
<section class="related"><h2>Calculadoras relacionadas</h2><ul>{rel}</ul></section>
</div>
{sidebar(p["key"])}
</div>'''
    return path, layout(path, p["title"], p["description"], content, [app, crumbs_ld, faq_ld], scripts=("core", "ui", p["js"]), ads=ads, og=p["slug"])


def keys(pages):
    return '<ul class="keys">' + "".join(
        f'<li><a class="key" href="{url_of(p["key"])}" data-kw="{esc(p["keyword"])}"><b aria-hidden="true">{p["symbol"]}</b><div><strong>{esc(p["name"])}</strong><span>{esc(p["card"])}</span></div></a></li>'
        for p in pages) + "</ul>"


def home():
    title = "Tu Calculadora: calculadoras online gratis en español"
    desc = "Calculadoras gratis en español: calcular IVA, cálculo IRPF 2026, IMC, préstamos, volumen y alquilar o comprar. Sin registro y desde el móvil."
    faq, faq_ld = faq_block(site_pages.HOME_FAQ)
    org = {"@type": "Organization", "name": NAME}
    web = {"@type": "WebSite", "name": NAME, "inLanguage": "es"}
    if SITE:
        org.update({"@id": absu("/#org"), "url": absu("/"), "logo": absu("/icon-512.png")})
        web.update({"url": absu("/"), "publisher": {"@id": absu("/#org")}})
    body = links('''<h2>Calculadoras de impuestos para 2026</h2>
<p>Con el <a href="{url:irpf}">cálculo IRPF 2026</a> sabrás cuánto te retienen y cuánto cobrarás cada mes. Para precios y facturas, <a href="{url:iva}">calcular IVA</a> añade o quita el 21 %, 10 % o 4 %. Si eres autónomo, el <a href="{url:iva2}">cálculo del impuesto al valor agregado</a> te dice cuánto sale tu liquidación.</p>
<h2>Préstamos, vivienda y dinero</h2>
<p>La <a href="{url:prestamos}">loan calculator</a> muestra la cuota mensual y los intereses de un préstamo. La <a href="{url:alquiler}">rent vs buy calculator</a> compara alquilar con comprar una casa. Para entender cuotas y probabilidades tienes la <a href="{url:apuestas}">bet calculator</a>, solo para mayores de 18 años.</p>
<h2>Salud y matemáticas</h2>
<p>En <a href="{url:imc}">IMC calcular</a> obtienes tu índice de masa corporal según tu peso y altura. La <a href="{url:volumen}">volume calculator</a> resuelve el volumen de cajas, depósitos o piscinas y lo pasa a litros.</p>
<h2>Cómo trabajamos</h2>
<p>Cada herramienta enseña la fórmula que usa, pone ejemplos y avisa de lo que no incluye. Cuando depende de una norma, enlazamos la fuente oficial. Puedes leer más en nuestra <a href="/metodologia/">metodología</a>.</p>''')
    content = f'''<div class="hero"><h1>Tu Calculadora: calculadoras online gratis</h1>
<p class="lead">Impuestos, préstamos, salud y medidas. Elige una tecla y calcula, sin registros.</p>
<input type="search" id="search" class="search" placeholder="Buscar: IVA, IRPF, préstamo…" aria-label="Buscar calculadora"></div>
{keys(CALCS)}
<p id="no-results" class="note" hidden>No hay ninguna calculadora con ese nombre. Prueba con «IVA», «préstamo» o «volumen».</p>
<article class="prose">{body}{ad("in_content")}{faq}</article>
<div style="height:40px"></div>'''
    return "/", layout("/", title, desc, content, [org, web, faq_ld], ads=True)


def hub(h):
    path = f"/{h['slug']}/"
    crumbs, crumbs_ld = breadcrumbs([("Inicio", "/"), (h["name"], path)])
    pages = [BY_KEY[k] for k in h["pages"]]
    items = {"@type": "ItemList", "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": p["name"]}, **({"url": absu(url_of(p["key"]))} if SITE else {})) for i, p in enumerate(pages)]}
    other = "finanzas" if h["slug"] == "impuestos" else "impuestos"
    content = f'''{crumbs}<h1>{h["h1"]}</h1><p class="lead">{h["lead"]}</p>{keys(pages)}
<article class="prose">{links(h["body"])}<p>Ver también: <a href="/{other}/">calculadoras de {other}</a> y <a href="/">todas las calculadoras</a>.</p></article><div style="height:40px"></div>'''
    return path, layout(path, h["title"], h["description"], content, [crumbs_ld, items], ads=False)


def info(p):
    path = f"/{p['slug']}/"
    crumbs, crumbs_ld = breadcrumbs([("Inicio", "/"), (p["name"], path)])
    content = f'{crumbs}<h1>{p["name"]}</h1><article class="prose">{p["body"]}<p class="meta">Última actualización: {UPDATED_ES}.</p></article><div style="height:40px"></div>'
    return path, layout(path, p["title"], p["description"], content, [crumbs_ld])


def write(rel, text):
    f = DIST / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def images():
    from PIL import Image, ImageDraw, ImageFont
    def font(size):
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    def key_icon(size):
        im = Image.new("RGB", (size, size), "#13203a")
        dr = ImageDraw.Draw(im)
        m = size * .16
        dr.rounded_rectangle([m, m, size - m, size - m], radius=size * .14, fill="#ffb703")
        for y in (.39, .54):
            dr.rounded_rectangle([size * .30, size * y, size * .70, size * (y + .075)], radius=size * .02, fill="#13203a")
        return im
    key_icon(180).save(DIST / "apple-touch-icon.png")
    key_icon(192).save(DIST / "icon-192.png")
    key_icon(512).save(DIST / "icon-512.png")
    key_icon(48).save(DIST / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    (DIST / "og").mkdir(exist_ok=True)
    cards = [("home", "Calculadoras online gratis")] + [(p["slug"], p["h1"]) for p in CALCS]
    try:
        for slug, text in cards:
            im = Image.new("RGB", (1200, 630), "#13203a")
            dr = ImageDraw.Draw(im)
            dr.rounded_rectangle([70, 70, 170, 170], radius=22, fill="#ffb703")
            for y in (102, 130):
                dr.rounded_rectangle([96, y, 144, y + 11], radius=3, fill="#13203a")
            dr.text((196, 92), NAME, font=font(46), fill="#ffffff")
            lines, line = [], ""
            for word in text.split():
                test = (line + " " + word).strip()
                if dr.textlength(test, font=font(64)) > 1050 and line:
                    lines.append(line); line = word
                else:
                    line = test
            lines.append(line)
            for i, l in enumerate(lines):
                dr.text((70, 270 + i * 88), l, font=font(64), fill="#d3e8d5")
            im.save(DIST / "og" / f"{slug}.png", optimize=True)
    except OSError as e:
        print("Aviso: no se generaron las imágenes sociales:", e)


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "static", DIST / "assets")
    pages = [home()] + [calc_page(p) for p in CALCS] + [hub(h) for h in site_pages.HUBS] + [info(p) for p in site_pages.info_pages(CFG)]
    for path, text in pages:
        write((path.strip("/") + "/index.html").lstrip("/"), text)

    nf = f'''<div class="hero"><h1>Página no encontrada</h1><p class="lead">La dirección no existe o ha cambiado. Elige una calculadora.</p></div>{keys(CALCS)}'''
    write("404.html", layout(None, "Página no encontrada | " + NAME, "La página solicitada no existe.", nf, [], robots="noindex,follow"))

    write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#13203a"/><rect x="10" y="10" width="44" height="44" rx="9" fill="#ffb703"/><path d="M19 25h26v5H19zm0 10h26v5H19z" fill="#13203a"/></svg>')
    write("site.webmanifest", json.dumps({"name": NAME, "short_name": "Calculadora", "lang": "es", "start_url": "/", "display": "standalone",
          "background_color": "#eef2f1", "theme_color": "#13203a",
          "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False))
    images()

    robots = "User-agent: *\nAllow: /\n"
    if SITE:
        urls = "".join(f"<url><loc>{absu(p)}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p, _ in pages)
        write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
        robots += f"\nSitemap: {absu('/sitemap.xml')}\n"
    write("robots.txt", robots)
    if ADS:
        write("ads.txt", f"google.com, {ADS.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")

    host = urlparse(SITE).netloc if SITE else ""
    redirect = "RewriteCond %{HTTPS} !=on\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n"
    if host:
        redirect = (f"RewriteCond %{{HTTPS}} !=on [OR]\nRewriteCond %{{HTTP_HOST}} !^{re.escape(host)}$ [NC]\n"
                    f"RewriteRule ^ https://{host}%{{REQUEST_URI}} [L,R=301]\n")
    write(".htaccess", f'''Options -Indexes
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
RewriteEngine On
{redirect}</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml text/plain application/xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType image/png "access plus 1 month"
ExpiresByType image/svg+xml "access plus 1 month"
ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
''')
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")

    print(f"Generadas {len(pages)} páginas en {DIST}")
    missing = [k for k in ("site_url", "email", "owner_id", "owner_address", "adsense_client") if not CFG[k]]
    if missing:
        print("PENDIENTE en config.json:", ", ".join(missing))


if __name__ == "__main__":
    main()
