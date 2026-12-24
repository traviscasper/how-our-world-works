"""python3 site/test_site.py shots | models : open the built site at phone and desktop size and look for trouble."""
import sys, os, json, http.server, threading, functools
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.abspath(__file__)); W = f'{R}/work'; H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=f'{R}/public'); H.log_message = lambda *a: None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a): super().__init__(*a, directory=f'{R}/public')
    def log_message(s, *a): pass
S = http.server.ThreadingHTTPServer(('127.0.0.1', 8123), Q); threading.Thread(target=S.serve_forever, daemon=True).start(); U = 'http://127.0.0.1:8123/index.html'; ARG = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
def watch(g): g.on('pageerror', lambda e: print('ERR', str(e)[:300])); g.on('console', lambda m: print('LOG', m.text[:200]) if m.type == 'error' and 'mp4' not in m.text else None)
HOOK = "window.__v=1"
with sync_playwright() as p:
    b = p.chromium.launch(args=ARG)
    if sys.argv[1] == 'shots':
        for nm, w, h in (('phone', 390, 844), ('desk', 1280, 800)):
            c = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=1, has_touch=nm == 'phone', is_mobile=nm == 'phone'); g = c.new_page(); watch(g); g.goto(U); g.wait_for_timeout(900); g.screenshot(path=f'{W}/{nm}_1.png'); print(nm, 'overflow', g.evaluate('document.documentElement.scrollWidth-innerWidth'))
            g.evaluate("document.querySelector('#pressure-part').scrollIntoView()"); g.wait_for_timeout(900); g.screenshot(path=f'{W}/{nm}_2.png')
            g.click('.card[href="#gas-pump-nozzle"]'); g.wait_for_timeout(900); g.screenshot(path=f'{W}/{nm}_3.png'); 
            (g.tap if nm == 'phone' else g.click)('#tab-m' if nm == 'phone' else '#m-load'); g.wait_for_selector('#mod.on', timeout=60000); g.wait_for_timeout(2500); g.screenshot(path=f'{W}/{nm}_4.png')
            x = g.locator('#c').bounding_box(); g.mouse.move(x['x']+x['width']*.5, x['y']+x['height']*.5); g.mouse.down(); g.mouse.move(x['x']+x['width']*.2, x['y']+x['height']*.35, steps=6); g.mouse.up(); g.wait_for_timeout(1500); g.screenshot(path=f'{W}/{nm}_5.png')
            g.evaluate("document.querySelector('.read').scrollIntoView()"); g.wait_for_timeout(500); g.screenshot(path=f'{W}/{nm}_6.png'); print(nm, 'overflow lesson', g.evaluate('document.documentElement.scrollWidth-innerWidth')); c.close()
    else:
        T = json.load(open(f'{R}/public/topics.json')); g = b.new_page(viewport=dict(width=480, height=480)); watch(g); g.goto(U.replace('index.html', 'viewer.js')); g.goto(U)
        g.evaluate("""async()=>{const {Viewer}=await import('./viewer.js');document.body.innerHTML='<canvas id=q style="position:fixed;inset:0;width:480px;height:420px;z-index:99"></canvas>';window.W=new Viewer(document.getElementById('q'));}""")
        for t in T:
            r = g.evaluate("""async([s,z,tt])=>{W.clear();W.clock=null;W.t=0;const a=performance.now();await W.load(s,z,()=>{});cancelAnimationFrame(W.raf);const miss=Object.entries(W.S.parts).filter(([k])=>k!=='root'&&!W.parts.some(p=>p.o.name===k||('car:'+p.o.name)===k)).map(q=>q[0]);const out=[];for(const f of [.3,.72]){W.free=false;W.at(tt*f);W.draw();out.push(W.canvas.toDataURL('image/jpeg',.85));}return[miss,out,Math.round(performance.now()-a)]}""", [t['slug'], t['bytes'], t['total']])
            import base64
            for k, o in enumerate(r[1]): open(f"{W}/v_{t['slug']}_{k}.jpg", 'wb').write(base64.b64decode(o.split(',')[1]))
            if r[0]: print(t['slug'], 'missing parts', r[0][:5])
        print('models checked', len(T))
    b.close()
