from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
import json, os
root=Path(__file__).resolve().parents[1];os.chdir(root)
out=root/"qa-resultados";out.mkdir(exist_ok=True)
server=ThreadingHTTPServer(("127.0.0.1",0),SimpleHTTPRequestHandler)
Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}"
axe=root/"node_modules/axe-core/axe.min.js"
reports=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width,height in [(320,568),(390,844),(844,390),(1024,600),(1440,900),(1920,1080)]:
        page=browser.new_page(viewport={"width":width,"height":height},reduced_motion="reduce")
        page.goto(base);page.wait_for_timeout(200)
        page.add_script_tag(path=str(axe))
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),width
        for sel in [".header-cta",".actions .primary",".hero-channels .quick-wa",".hero-channels .quick-gmail"]:
            loc=page.locator(sel);assert loc.is_visible(),(width,sel)
            r=loc.bounding_box();assert r["x"]>=-1 and r["x"]+r["width"]<=width+1,(width,sel,r)
        if width<1101:
            page.locator(".menu").click();assert page.locator("#nav a").first.is_visible()
            page.keyboard.press("Escape");assert page.locator(".menu").get_attribute("aria-expanded")=="false"
        for state in ["initial","expanded"]:
            if state=="expanded":
                page.locator("#board-toggle summary").click()
                page.locator(".quote-wrap summary").click()
                page.locator("#quote-form button[type=submit]").click()
            r=page.evaluate("async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})")
            reports.append({"width":width,"height":height,"state":state,"violations":[{"id":v["id"],"impact":v["impact"],"nodes":[n["target"] for n in v["nodes"]]} for v in r["violations"]],"incomplete":len(r["incomplete"])})
        page.close()
    browser.close()
(out/"accessibility.json").write_text(json.dumps(reports,indent=2))
print(json.dumps(reports))
assert not any(r["violations"] for r in reports),"axe detected violations; see accessibility.json"
