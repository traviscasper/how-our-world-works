"""python3 render_film.py film|short [--stills t1,t2,...] [--scale .5] [--workers 2]
Steps the page clock, one encoded file per chunk, joined without re-encoding."""
import sys, os, base64, subprocess, argparse, time, json, multiprocessing as mp
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); a = argparse.ArgumentParser(); a.add_argument('--bake', action='store_true'); a.add_argument('kind'); a.add_argument('--stills'); a.add_argument('--scale', type=float, default=1); a.add_argument('--workers', type=int, default=2); a.add_argument('--episode', default='001-four-stroke-engine'); a.add_argument('--from_', type=float, default=0); a.add_argument('--to', type=float, default=1e9)
A = a.parse_args(); E = f'{R}/episodes/{A.episode}'; B = f'{R}/build/{A.episode}'; os.makedirs(B, exist_ok=True)
def page(p):
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); g = b.new_page(); g.on('console', lambda m: print('PAGE', m.text[:300]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text else None); g.on('pageerror', lambda e: print('ERR', e)); g.goto(f'file://{B}/film.html'); g.wait_for_function('window.setup'); info = g.evaluate('([k,s])=>window.setup(k,s)', [A.kind, A.scale]); return b, g, info
def chunk(job):
    n, lo, hi = job; f = f'{B}/{A.kind}_{n:03d}.mp4'; tmp = f'{B}/{A.kind}_{n:03d}.part.mp4'
    with sync_playwright() as p:
        b, g, _ = page(p); x = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', tmp], stdin=subprocess.PIPE)
        for i in range(lo, hi): x.stdin.write(base64.b64decode(g.evaluate('i=>window.frame(i)', i).split(',')[1]))
        x.stdin.close(); assert x.wait() == 0; os.rename(tmp, f); b.close()
    print('chunk', n, 'done', time.strftime('%X'), flush=True); return f
if __name__ == '__main__':
    import fcntl; lk = open(f'{R}/build/.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)   # packing and bundling share one file
    subprocess.run([sys.executable, f'{R}/pipeline/pack.py', A.episode], check=True)
    subprocess.run([f'{R}/node_modules/.bin/esbuild', f'{E}/film/film.js', '--bundle', f'--outfile={B}/film.bundle.js', '--log-level=warning', '--minify'], check=True); open(f'{B}/film.html', 'w').write('<!doctype html><meta charset=utf-8><body><script src=film.bundle.js></script>')
    fcntl.flock(lk, fcntl.LOCK_UN)
    with sync_playwright() as p:
        b, g, info = page(p); json.dump(info, open(f'{B}/{A.kind}_info.json', 'w')); print('total', info['total'], {k: v['at'] if isinstance(v, dict) else v for k, v in info['cues'].items()})
        if A.bake:
            fr = list(range(0, info['frames'], 3)); json.dump({'fps': 30, 'step': 3, 'frames': info['frames'], 'cues': info['cues'], 'data': [g.evaluate('i=>window.bake(i)', i) for i in fr]}, open(f'{B}/{A.kind}_bake.json', 'w')); print('baked', len(fr), 'poses'); b.close(); sys.exit()
        if A.stills:
            for t in A.stills.split(','):
                t0 = time.time(); d = g.evaluate('i=>window.frame(i)', round(float(t)*30)); open(f'{B}/still_{A.kind}_{float(t):05.1f}.jpg', 'wb').write(base64.b64decode(d.split(',')[1])); print(t, round(time.time()-t0, 2), 's')
            b.close(); sys.exit()
        b.close()
    lo, hi = max(0, round(A.from_*30)), min(info['frames'], round(min(A.to, 1e6)*30)); step = 150; jobs = [(i//step, i, min(i+step, info['frames'])) for i in range(0, info['frames'], step) if i < hi and i+step > lo]
    with mp.Pool(A.workers, maxtasksperchild=1) as pool: pool.map(chunk, jobs, chunksize=1)
    n = (info['frames']+step-1)//step; open(f'{B}/{A.kind}.txt', 'w').write(''.join(f"file '{B}/{A.kind}_{i:03d}.mp4'\n" for i in range(n))); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{B}/{A.kind}.txt', '-c', 'copy', f'{B}/{A.kind}_silent.mp4'], check=True); print('joined')
