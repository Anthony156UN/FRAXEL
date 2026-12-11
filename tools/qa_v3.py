"""Pruebas de la rama V3; no envían consultas ni publican el sitio."""
import json
import re
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, unquote
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "qa-resultados"
OUT.mkdir(exist_ok=True)
PAGES = ["index.html", "demos/ejemplos/carta.html", "demos/ejemplos/catalogo.html", "demos/ejemplos/web.html"]
WIDTHS = [320, 360, 390, 430, 768, 1024, 1366, 1920]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}"
results = []
failures = []

def check(name, fn):
    try:
        value = fn()
        results.append({"test": name, "ok": True, "detail": value})
    except Exception as exc:
        failures.append(name)
        results.append({"test": name, "ok": False, "detail": str(exc)})

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def layout(page, path, width, engine):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(f"{BASE}/{path}", wait_until="load")
    page.evaluate("document.fonts.ready")
    page.evaluate("new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))")
    actual = page.evaluate("({scroll:document.documentElement.scrollWidth, inner:innerWidth})")
    if actual["scroll"] > actual["inner"] + 1:
        offenders=page.evaluate("Array.from(document.querySelectorAll('body *')).filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,10).map(e=>({tag:e.tagName,cls:e.className,right:e.getBoundingClientRect().right}))")
        raise AssertionError(f"Desbordamiento: {actual}; elementos: {offenders}")
    dup = page.evaluate("Array.from(document.querySelectorAll('[id]')).map(e=>e.id).filter((id,i,a)=>a.indexOf(id)!==i)")
    require(not dup, f"IDs repetidos: {dup}")
    anchors = page.evaluate("Array.from(document.querySelectorAll('a[href^=\"#\"]')).map(a=>a.hash.slice(1)).filter(id=>id&&!document.getElementById(id))")
    require(not anchors, f"Anclas sin destino: {anchors}")
    if width in (390, 1366):
        page.screenshot(path=str(OUT / f"{engine}-{Path(path).stem}-{width}.png"), full_page=True, animations="disabled")
    return actual

def quote(page):
    page.goto(BASE + "/index.html", wait_until="domcontentloaded")
    page.locator("#servicio-catalogo .v3-service-detail summary").click()
    require(page.locator("#servicio-catalogo details").get_attribute("open") is not None, "Ficha no abre")
    page.locator("#servicio-catalogo [data-quote-service]").click()
    require(page.locator("#quote-service").input_value()=="Catálogo digital", "Servicio no seleccionado")
    page.locator("#quote-business").fill("Tienda de prueba")
    page.locator("#quote-details").fill("Catálogo de ejemplo")
    page.locator("#quote-prepare").click()
    require(page.locator("#quote-result").is_visible(), "Consulta no visible")
    require("Tienda de prueba" in page.locator("#quote-message").input_value(), "Mensaje incompleto")
    require("Catálogo digital" in unquote(page.locator("#quote-wa").get_attribute("href") or ""), "WhatsApp incorrecto")
    require("Catálogo digital" in unquote(page.locator("#quote-gmail").get_attribute("href") or ""), "Gmail incorrecto")
    require((page.locator("#quote-mailto").get_attribute("href") or "").startswith("mailto:"), "Correo incorrecto")
    require(page.locator("#quote-web").is_hidden(), "Receptor sin configurar visible")
    require("no se ha enviado" in page.locator("#quote-status").inner_text(), "Estado falso")
    return "Mensaje preparado; sin solicitudes externas"

def menu(page):
    page.set_viewport_size({"width":390,"height":844})
    page.goto(BASE+"/index.html",wait_until="domcontentloaded")
    page.locator(".menu-toggle").click()
    require(page.locator("#mobile-menu").is_visible(),"Menú no abre")
    page.keyboard.press("Escape")
    require(page.locator("#mobile-menu").is_hidden(),"Escape no cierra")
    require(page.locator(".menu-toggle").evaluate("el=>el===document.activeElement"),"Foco no restaurado")
    page.locator(".menu-toggle").click()
    page.locator("#mobile-menu a[href='#cotizacion']").click()
    require(page.locator("#mobile-menu").is_hidden(),"Menú no cierra al navegar")
    require(page.locator("#cotizacion").evaluate("el=>el===document.activeElement"),"Foco de sección incorrecto")
    return "Menú, Escape, foco y enlace"

def demo(page,path,category,search):
    page.goto(f"{BASE}/{path}",wait_until="domcontentloaded")
    page.locator(f"[data-filter='{category}']").click()
    require(page.locator(".item:visible").count()>0,"Filtro vacío")
    require(page.locator(".item:visible").evaluate_all("(els,cat)=>els.every(e=>e.dataset.category===cat)",category),"Categoría incorrecta")
    page.locator("#buscar").fill(search)
    require(page.locator(".item:visible").count()==1,"Búsqueda incorrecta")
    page.locator("#buscar").fill("zzzzzzzz")
    require(page.locator(".item:visible").count()==0,"Estado vacío incorrecto")
    page.locator("#reset-search").click()
    require(page.locator(".item:visible").count()==4,"Restablecer incorrecto")
    expected = "Carta web interactiva" if path.endswith("carta.html") else "Catálogo digital"
    page.locator(".callout a.cta").first.click()
    page.wait_for_url("**/index.html?servicio=*#cotizacion")
    page.wait_for_load_state("domcontentloaded")
    expect(page.locator("#quote-service")).to_have_value(expected, timeout=5000)
    return "Filtro, búsqueda, restablecimiento y cotización"

def asset_check(page):
    page.goto(BASE+"/index.html",wait_until="domcontentloaded")
    paths=page.evaluate("Array.from(document.querySelectorAll('img[src],source[srcset],link[rel=stylesheet],script[src]')).flatMap(e=>{const v=e.getAttribute('src')||e.getAttribute('href')||e.getAttribute('srcset');return v?[v.split(' ')[0]]:[]}).filter(v=>!v.startsWith('http'))")
    paths += ["img/gallito-orbita-640.webp","img/fraxel-social-v3.jpg","videos/anthony-original.mp4","videos/anthony-mobile.mp4"]
    missing=[p for p in paths if not (ROOT / urlparse(p).path).is_file()]
    require(not missing,f"Recursos ausentes: {missing}")
    return len(paths)

def photos(page,path):
    page.goto(f"{BASE}/{path}",wait_until="domcontentloaded")
    imgs=page.locator("img")
    require(imgs.count()>0,"No hay imágenes para comprobar")
    page.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
    page.wait_for_function("Array.from(document.images).every(i=>i.complete)",timeout=30000)
    failed=imgs.evaluate_all("els=>els.filter(i=>!i.naturalWidth).map(i=>i.src)")
    require(not failed,f"Imágenes fallidas: {failed}")
    page.screenshot(path=str(OUT / f"fotos-{Path(path).stem}.png"),full_page=True,animations="disabled")
    return imgs.count()

with sync_playwright() as p:
    for engine in ("chromium","webkit"):
        browser=getattr(p,engine).launch()
        context=browser.new_context(reduced_motion="reduce")
        context.route("**/*",lambda route: route.continue_() if route.request.url.startswith(BASE) else route.abort())
        page=context.new_page()
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        for path in PAGES:
            for width in WIDTHS:
                check(f"{engine}/{path}/{width}",lambda path=path,width=width:layout(page,path,width,engine))
        check(engine+"/cotizacion",lambda:quote(page))
        check(engine+"/menu",lambda:menu(page))
        check(engine+"/carta",lambda:demo(page,PAGES[1],"Fondos","pasta"))
        check(engine+"/catalogo",lambda:demo(page,PAGES[2],"Ropa","clasico"))
        check(engine+"/recursos-locales",lambda:asset_check(page))
        check(engine+"/errores-JS",lambda:require(not errors,errors))
        context.close()
        browser.close()
    browser=p.chromium.launch()
    context=browser.new_context(viewport={"width":1366,"height":900},reduced_motion="reduce")
    context.route("**/*",lambda route: route.continue_() if route.request.url.startswith(BASE) else route.abort())
    page=context.new_page()
    for path in PAGES:
        check("fotos/"+path,lambda path=path:photos(page,path))
    context.close()
    browser.close()

server.shutdown()
(OUT/"resultados.json").write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"tests":len(results),"passed":len(results)-len(failures),"failed":failures},ensure_ascii=False))
if failures:
    raise SystemExit(1)
