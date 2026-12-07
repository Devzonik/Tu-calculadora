#!/usr/bin/env python3
"""Revisa dist/: metadatos, H1, enlaces internos, JSON-LD y páginas huérfanas."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.h1 = 0; self.title = ""; self.desc = ""; self.links = []; self.assets = []
        self.ids = []; self.ld = []; self._t = None; self.words = []; self._skip = 0; self.canonical = ""
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "h1": self.h1 += 1
        if tag in ("title",): self._t = "title"
        if tag == "script" and a.get("type") == "application/ld+json": self._t = "ld"
        elif tag == "script": self._skip += 1
        if tag == "meta" and a.get("name") == "description": self.desc = a["content"]
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a["href"]
        if "id" in a: self.ids.append(a["id"])
        if tag == "a" and a.get("href", "").startswith("/"): self.links.append(a["href"])
        for k in ("src", "href"):
            if tag in ("script", "link") and a.get(k, "").startswith("/"): self.assets.append(a[k])
    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            if tag == "script" and self._t != "ld": self._skip -= 1
            self._t = None
    def handle_data(self, d):
        if self._t == "title": self.title += d
        elif self._t == "ld": self.ld.append(d)
        elif not self._skip: self.words += d.split()

errors, titles, inbound, report = [], {}, {}, []
for f in sorted(DIST.rglob("*.html")):
    rel = f.relative_to(DIST).as_posix()
    p = P(); p.feed(f.read_text(encoding="utf-8"))
    url = "/" + rel.replace("index.html", "")
    if p.h1 != 1: errors.append(f"{url}: {p.h1} H1")
    if rel != "404.html":
        if len(p.title) > 60: errors.append(f"{url}: título {len(p.title)}")
        if not 100 <= len(p.desc) <= 160: errors.append(f"{url}: descripción {len(p.desc)}")
        if p.title in titles: errors.append(f"{url}: título duplicado")
        titles[p.title] = url
    dup = {i for i in p.ids if p.ids.count(i) > 1}
    if dup: errors.append(f"{url}: ids duplicados {dup}")
    for l in p.links + p.assets:
        t = l.split("?")[0].split("#")[0]
        target = DIST / t.lstrip("/")
        if t.endswith("/"): target = target / "index.html"
        if not target.exists(): errors.append(f"{url}: enlace roto {l}")
    for l in set(p.links):
        if l != url: inbound.setdefault(l, set()).add(url)
    for blob in p.ld: json.loads(blob)
    if "{url:" in f.read_text(encoding="utf-8"): errors.append(f"{url}: marcador sin sustituir")
    report.append((url, len(p.title), len(p.desc), len(p.words)))
for url, *_ in report:
    if url not in ("/404.html",) and url not in inbound: errors.append(f"{url}: huérfana")
print(f"{'página':40}{'título':>7}{'desc':>6}{'palabras':>9}{'enlaces entrantes':>19}")
for u, t, d, w in report:
    print(f"{u:40}{t:>7}{d:>6}{w:>9}{len(inbound.get(u, [])):>19}")
print("\n".join(errors) or "SIN ERRORES")
sys.exit(1 if errors else 0)
