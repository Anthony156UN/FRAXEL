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
            for sel in (".header-cta",".hero-channels .quick-wa",".hero-channels .quick-gmail","#wa-direct","#gmail-direct"):
                assert page.locator(sel).is_visible(),(engine,width,sel)
            assert page.locator(".service").count()==6
            assert page.locator(".service .demo-link").count()==5
            page.locator('[data-service="Catálogo digital"]').click()
            assert page.locator("#service").input_value()=="Catálogo digital"
            assert "Catálogo digital" in page.locator("#selected-service").inner_text()
            assert "Catálogo digital" in unquote(page.locator("#wa-direct").get_attribute("href"))
            page.locator(".quote-wrap summary").click()
            page.locator("#details").fill("Prueba sin envío")
            page.locator("#quote-form button[type=submit]").click()
            assert "Prueba sin envío" in page.locator("#message").input_value()
            page.locator("#message").fill("Prueba editada")
            assert "Prueba editada" in unquote(page.locator("#send-gmail").get_attribute("href"))
            page.locator("#board-toggle summary").click()
            assert not page.locator("#play").get_attribute("aria-pressed")=="true"
            page.locator("#next").click()
            assert "Estrategia" in page.locator("#stage-title").inner_text()
            page.locator("#motion").click()
            assert page.locator("#play").is_disabled()
            page.locator("#motion").click()
            assert page.locator("#play").is_enabled()
            page.locator("#board-toggle summary").click()
            assert not errors,(engine,width,errors)
            assert not bad,(engine,width,bad)
            results.append({"engine":engine,"width":width,"passed":True})
            if width in (390,1440):
                page.goto(base+"/index.html");page.screenshot(path=str(out/f"{engine}-{width}.png"),full_page=True,animations="disabled")
            page.close()
        page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
        page.goto(base+"/index.html")
        assert page.locator("#wa-direct").is_visible() and page.locator("#gmail-direct").is_visible()
        assert page.locator("#nav a").first.is_visible()
        page.close()
        for demo in ("menu-qr.html","basica.html","carta.html","web.html","catalogo.html"):
            page=browser.new_page(viewport={"width":390,"height":844})
            assert page.goto(base+"/demos/ejemplos/"+demo).ok
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),demo
            page.locator('a[href*="?servicio="]').click()
            assert page.locator("#service").input_value()
            assert page.locator("#service").input_value() in page.locator("#selected-service").inner_text()
            page.close()
        browser.close()
assert (ROOT/"demos/ejemplos/menu-demo.pdf").read_bytes().startswith(b"%PDF-")
(out/"results.json").write_text(json.dumps(results,indent=2))
print(json.dumps(results))
