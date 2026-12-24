"""python3 site/export_look.py [slug ...] : clean preview pictures and material colours from each Short's own scene."""
import sys, os, json, base64, subprocess
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); W = f'{R}/site/work'; T = json.load(open(f'{R}/site/preview_times.json')) if os.path.exists(f'{R}/site/preview_times.json') else {}
eps = [e for e in sorted(os.listdir(f'{R}/episodes')) if e[:3].isdigit() and e[:3] not in ('001', '002') and (len(sys.argv) < 2 or e[4:] in sys.argv[1:])]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for e in eps:
        s = e[4:]; B = f'{R}/build/{e}'; subprocess.run([sys.executable, f'{R}/pipeline/pack.py', e], check=True, stdout=subprocess.DEVNULL)
        subprocess.run([f'{R}/node_modules/.bin/esbuild', f'{R}/episodes/{e}/film/film.js', '--bundle', f'--outfile={B}/film.bundle.js', '--log-level=warning', '--minify'], check=True)
        open(f'{B}/film.html', 'w').write('<!doctype html><meta charset=utf-8><body><script src=film.bundle.js></script>'); g = b.new_page(); g.on('pageerror', lambda x: print('ERR', e, x)); g.goto(f'file://{B}/film.html'); g.wait_for_function('window.setup'); info = g.evaluate("window.setup('short', .5)")
        json.dump(g.evaluate('window.mats()'), open(f'{W}/{s}.mats.json', 'w')); n = info['frames']; json.dump(g.evaluate('n=>Array.from({length:Math.ceil(n/3)},(_,k)=>window.camd(k*3))', n), open(f'{W}/{s}.camd.json', 'w'))
        if 'hero' in sys.argv: open(f'{W}/hero.jpg', 'wb').write(base64.b64decode(g.evaluate('([i,w,h,z])=>window.clean(i,w,h,z)', [int(n*.3), 2000, 1300, 1.75]).split(',')[1])); g.close(); continue
        times = [T[s][0]] if s in T else [.3, .5, .72]; z = T[s][1] if s in T and len(T[s]) > 1 else 1.9
        for k, f in enumerate(times): open(f'{W}/{s}_{k}.jpg', 'wb').write(base64.b64decode(g.evaluate('([i,w,h,z])=>window.clean(i,w,h,z)', [int(n*f), 960, 720, z]).split(',')[1]))
        g.close(); print(s, flush=True)
    b.close()
