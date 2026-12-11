"""Descarga recursos autorizados de las demos y genera capturas reales.
Ejecutar exclusivamente en una rama de desarrollo. No publica el sitio.
"""
import html
import io
import json
import re
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image, ImageOps
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "img" / "demos"
OUT.mkdir(parents=True, exist_ok=True)
DEMOS = ["carta", "catalogo", "web"]
# La rama se valida de nuevo antes de guardar los recursos.
PATTERN = re.compile(r'src="(https://images\.pexels\.com/photos/(\d+)/[^"]+)"')
manifest = {}
def fetch_photo(url, ident):
    if ident in manifest:
        return
    source = html.unescape(url)
    for attempt in range(3):
        try:
            req = Request(source, headers={"User-Agent": "Mozilla/5.0"})
            with urlopen(req, timeout=30) as response:
                data = response.read(12_000_001)
            if len(data) > 12_000_000:
                raise ValueError("Imagen excede límite")
            with Image.open(io.BytesIO(data)) as original:
                im = ImageOps.exif_transpose(original).convert("RGB")
                im.thumbnail((1000, 1000), Image.Resampling.LANCZOS)
                if min(im.size) < 200:
                    raise ValueError("Imagen demasiado pequeña")
                path = OUT / f"foto-{ident}.webp"
                im.save(path, "WEBP", quality=81, method=6)
            manifest[ident] = {"source": source, "license": "https://www.pexels.com/license/", "path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size}
            return
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2)
for demo in DEMOS:
    path = ROOT / "demos" / "ejemplos" / (demo + ".html")
    content = path.read_text(encoding="utf-8")
    def replace(match):
        url, ident = match.groups()
        fetch_photo(url, ident)
        return f'src="../../img/demos/foto-{ident}.webp"'
    updated, count = PATTERN.subn(replace, content)
    if count == 0:
        raise RuntimeError(f"Sin fotos en {demo}")
    path.write_text(updated, encoding="utf-8")

server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width":1366,"height":860},device_scale_factor=1,reduced_motion="reduce")
        context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base) else route.abort())
        page = context.new_page()
        for demo in DEMOS:
            page.goto(f"{base}/demos/ejemplos/{demo}.html",wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
            page.wait_for_function("Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)")
            page.evaluate("window.scrollTo(0,0)")
            screenshot=page.screenshot(animations="disabled")
            im=Image.open(io.BytesIO(screenshot)).convert("RGB")
            im.thumbnail((900, 570),Image.Resampling.LANCZOS)
            im.save(OUT / f"preview-{demo}.webp","WEBP",quality=84,method=6)
        browser.close()
finally:
    server.shutdown()

index = ROOT / "index.html"
content = index.read_text(encoding="utf-8")
for demo, name in [("carta","Carta digital"),("catalogo","Catálogo digital"),("web","Web empresarial")]:
    pattern = re.compile(r'(<a class="v3-demo-photo" href="demos/ejemplos/'+demo+r'\.html"[^>]*>\s*)<img[^>]+>')
    replacement = r'\g<1><img src="img/demos/preview-'+demo+r'.webp" loading="lazy" decoding="async" width="900" height="566" alt="Captura real de la demostración '+name+r'">'
    content, count = pattern.subn(replacement, content)
    if count != 1:
        raise RuntimeError(f"Vista previa no encontrada: {demo}")
index.write_text(content,encoding="utf-8")
(OUT/"creditos.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"photos":len(manifest),"previews":3,"bytes":sum(p.stat().st_size for p in OUT.glob("*.webp"))},ensure_ascii=False))
