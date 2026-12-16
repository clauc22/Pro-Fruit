#!/usr/bin/env python3
"""Recorre el prototipo con Playwright y guarda todas las frases que la voz guiada lee,
para cada idioma, en tools/frases.json. Uso:  python3 tools/extraer-frases.py
Requiere:  pip install playwright && playwright install chromium"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
RAIZ = pathlib.Path(__file__).resolve().parent.parent
URL = (RAIZ / 'index.html').as_uri()
RUT = '12345678-5'
SPEAK = "() => { try { return vchunks(vlines()); } catch (e) { return []; } }"

def recorrer(pg, rol, acum):
    def paso():
        pg.wait_for_timeout(150)
        for f in pg.evaluate(SPEAK):
            acum.setdefault(f, 0)
    def c(sel):
        loc = pg.locator(sel)
        try:
            if loc.count(): loc.first.click(timeout=2500); return True
        except Exception: pass
        return False
    def a_lista():
        # desde cualquier pantalla (aunque el menú esté oculto) vuelve a la lista de módulos
        pg.evaluate("() => { const b = document.querySelector('[data-a=\"nav\"][data-to=\"mods\"]'); if (b) b.click(); }")
        pg.wait_for_timeout(150)
        return True
    paso()
    c('[data-a="go"][data-to="welcome"]'); paso()
    c('[data-a="go"][data-to="rut"]'); paso()
    c('[data-a="rutGo"]'); paso()                       # error por RUT vacío
    pg.fill('#rutIn', RUT); c('[data-a="rutGo"]'); paso()
    c('[data-a="pick"][data-r="%s"]' % rol); pg.wait_for_timeout(500); paso()
    c('[data-a="nav"][data-to="mods"]'); paso()
    claves = pg.evaluate("[...new Set([...document.querySelectorAll('#view [data-a=openMod][data-k]')].map(e=>e.dataset.k))]")
    for k in claves:
        a_lista(); paso()
        if not c('#view [data-a="openMod"][data-k="%s"]' % k): continue
        paso()
        for _ in range(3):
            c('[data-a="nextStep"]'); paso()
        for q in range(3):
            for i in range(3):
                pg.locator('[data-a="ans"][data-i="%d"]' % i).click(); paso()
                if pg.locator('#fb .note.ok').count(): break
            c('[data-a="nextQ"]' if q < 2 else '[data-a="finish"]'); paso()
    for to in ('home', 'mods', 'docs', 'route', 'help'):
        c('[data-a="nav"][data-to="%s"]' % to); paso()
    c('[data-a="tab"][data-t="his"]'); paso()
    c('[data-a="nav"][data-to="docs"]'); c('[data-a="openDoc"]'); paso()
    c('[data-a="nav"][data-to="help"]')
    for d in pg.locator('details').all(): d.locator('summary').click()
    paso()
    c('[data-a="offline"]'); paso()
    c('[data-a="nav"][data-to="mods"]'); paso()

def main():
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for lang in ('es', 'en', 'fr'):
            acum = {}
            for rol in ('cosecha', 'packing'):
                pg = b.new_page(viewport={'width': 390, 'height': 844})
                pg.add_init_script("window.speechSynthesis&&0")
                pg.goto(URL + '?lang=' + lang); pg.wait_for_timeout(400)
                try: recorrer(pg, rol, acum)
                except Exception as e: print('aviso', lang, rol, str(e)[:120])
                # frases fijas fuera de las pantallas
                for f in pg.evaluate("() => vchunks([T('Voz guiada activada. Toca Escuchar para oír esta pantalla.')])"):
                    acum.setdefault(f, 0)
                pg.close()
            res[lang] = sorted(acum)
            print(lang, len(res[lang]), 'frases,', sum(len(x) for x in res[lang]), 'caracteres')
        b.close()
    (RAIZ / 'tools' / 'frases.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')

if __name__ == '__main__':
    main()
