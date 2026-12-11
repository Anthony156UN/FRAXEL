from playwright.sync_api import sync_playwright
from pathlib import Path
import json,threading,os
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from functools import partial
root=Path(__file__).resolve().parents[1];out=root/'qa-resultados';out.mkdir(exist_ok=True)
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
BASE=f'http://127.0.0.1:{server.server_port}'
paths=['index.html','demos/ejemplos/carta.html','demos/ejemplos/catalogo.html','demos/ejemplos/web.html'];results=[]
with sync_playwright() as p:
 b=p.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH'],'args':['--no-sandbox']} if os.environ.get('CHROMIUM_PATH') else {}))
 for width in [390,1366]:
  ctx=b.new_context(viewport={'width':width,'height':900},reduced_motion='reduce')
  ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
  page=ctx.new_page()
  for path in paths:
   page.goto(BASE+'/'+path)
   page.add_script_tag(path=os.environ.get('AXE_PATH','node_modules/axe-core/axe.min.js'))
   result=page.evaluate("async()=>{let r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {violations:r.violations,incomplete:r.incomplete.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)}))}}")
   results.append({'page':path,'width':width,**result})
  page.goto(BASE+'/index.html#cotizacion');page.locator('#cotizacion').scroll_into_view_if_needed();page.screenshot(path=str(out/f'contacto-{width}.png'))
  ctx.close()
 b.close()
server.shutdown();(out/'axe.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print(json.dumps([{'page':r['page'],'width':r['width'],'violations':[{'id':v['id'],'nodes':[n['target'] for n in v['nodes']]} for v in r['violations']]} for r in results]))

if any(r["violations"] for r in results): raise SystemExit(1)
