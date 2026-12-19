from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
import json, os
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server=ThreadingHTTPServer(("127.0.0.1",0),SimpleHTTPRequestHandler)
Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}"
out=ROOT/"qa-resultados";out.mkdir(exist_ok=True)
results=[]
with sync_playwright() as p:
    for engine in ("chromium","webkit"):
        browser=getattr(p,engine).launch()
        for width in (320,390,768,1024,1440,1920):
            page=browser.new_page(viewport={"width":width,"height":844})
            errors=[];bad=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            page.on("response",lambda r:bad.append(r.url) if r.status>=400 and r.url.startswith(base) else None)
            page.goto(base+"/index.html");page.wait_for_timeout(350)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),(engine,width,"overflow")
            for sel in (".talk",".actions .fast",".actions .secondary",".reach .fast","#gmail-direct"):
                assert page.locator(sel).is_visible(),(engine,width,sel)
            assert page.locator("[data-service-card]").count()==6
            assert page.locator(".services .textlink").count()==5
            page.locator('[data-tab="3"]').click()
            page.locator('.services [data-service="Catálogo digital"]').click()
            assert page.locator("#service").input_value()=="Catálogo digital"
            assert "Catálogo digital" in unquote(page.locator(".reach .fast").get_attribute("href"))
            page.locator("#details").fill("Prueba sin envío")
            page.locator("#quote button[type=submit]").click()
            assert "Prueba sin envío" in page.locator("#message").input_value()
            page.locator("#message").fill("Prueba editada")
            assert "Prueba editada" in unquote(page.locator("#send-gmail").get_attribute("href"))
            page.keyboard.press("Escape")
            page.locator("#motion").click()
            assert page.locator("#motion").get_attribute("aria-pressed")=="true"
            page.locator('[data-step="1"]').click()
            assert "carta.html" in page.locator(".piece:visible").get_attribute("href")
            page.locator("#motion").click()
            assert page.locator("#motion").get_attribute("aria-pressed")=="false"
            assert not errors,(engine,width,errors)
            assert not bad,(engine,width,bad)
            results.append({"engine":engine,"width":width,"passed":True})
            if width in (390,1440):
                page.goto(base+"/index.html");page.screenshot(path=str(out/f"{engine}-{width}.png"),full_page=True,animations="disabled")
            page.close()
        page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
        page.goto(base+"/index.html")
        assert page.locator(".reach .fast").is_visible() and page.locator("#gmail-direct").is_visible()
        assert page.locator("#nav a").first.is_visible()
        page.close()
        for demo in ("altura.html","menu-qr.html","basica.html","carta.html","web.html","catalogo.html"):
            page=browser.new_page(viewport={"width":390,"height":844})
            assert page.goto(base+"/demos/ejemplos/"+demo).ok
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),demo
            page.locator('a[href*="?servicio="]').click()
            assert page.locator("#service").input_value()
            assert page.locator("#service").input_value() in unquote(page.locator(".reach .fast").get_attribute("href"))
            page.close()
        browser.close()
assert (ROOT/"demos/ejemplos/menu-demo.pdf").read_bytes().startswith(b"%PDF-")
(out/"results.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results))
