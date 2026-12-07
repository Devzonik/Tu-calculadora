# Tu Calculadora

Sitio estático en español (HTML, CSS y JavaScript sin dependencias).

- `dist/`  → lo que se sube al hosting (a la raíz del dominio)
- `config.json` → dominio, datos legales y AdSense
- `content/` → textos, FAQs, título y meta descripción de cada página
- `static/` → estilos y lógica de las calculadoras

## 1. Before you upload (required)
Fill in `config.json`:

| Field | Example | Why |
|---|---|---|
| site_url | https://www.yourdomain.com | canonical tags, sitemap.xml, social images |
| email | contacto@yourdomain.com | contact, privacy and legal pages |
| owner_id, owner_address | tax ID and address | Spanish LSSI "aviso legal" for a commercial site |
| search_console | verification code | optional |

Then run `python3 build.py` (needs Python 3; `pip install pillow`).
Without `site_url` there is no sitemap and no canonical tag.

## 2. Upload
Upload the **contents** of `dist/` to the domain root (public_html on Hostinger/cPanel; or drag the folder
into Cloudflare Pages / Netlify). `.htaccess` is a hidden file: make sure it is uploaded.
On Cloudflare Pages / Netlify set the HTTPS and www redirect in their dashboard.

## 3. Get indexed (day 1)
1. Add the domain in Google Search Console and verify it.
2. Submit `https://yourdomain/sitemap.xml`.
3. Use "URL inspection → Request indexing" on the home page and the 8 calculators.
4. Add the site to Bing Webmaster Tools (it can import from Search Console).
5. Check speed in PageSpeed Insights.

## 4. AdSense
1. Apply once the site is live, indexed and has the legal details filled in.
2. Put your `ca-pub-…` in `adsense_client`, rebuild, upload. This adds the AdSense script and `ads.txt`.
3. In AdSense → Privacy & messaging, publish the **European regulations** message (Google's certified
   consent tool). It is required to serve ads in the EEA, UK and Switzerland. Do not add a home-made banner.
4. For ads, either turn on Auto ads, or create display units and paste their IDs into `ad_slots`.
5. Never click your own ads or ask others to.

The betting calculator has ads switched off on purpose (gambling is a restricted category). Change
`ads=False` in `content/apuestas.py` only if you accept that risk. Also consider blocking gambling ads
in AdSense → Blocking controls.

## 5. Ranking plan (first 90 days)
- Publish 2–3 supporting guides per week that link to a calculator, e.g. "IRPF 2026 con 30.000 €",
  "cómo quitar el IVA de una factura", "TIN vs TAE", "ITP por comunidad".
- Start with long-tail queries; head terms such as "calcular IVA" are very competitive.
- Earn real links (forums, gestorías, local blogs). Do not buy link packages.
- Every week, check Search Console for queries ranking in positions 8–20 and improve those pages.

## 6. Keep it correct
IRPF and Social Security figures are for **2026**. In January 2027 update `static/js/core.js`,
`content/irpf.py` and the `updated` date in `config.json`.

## Tests
`node tests/test_core.js` (math) · `python3 tests/check_site.py` (titles, links, schema)
