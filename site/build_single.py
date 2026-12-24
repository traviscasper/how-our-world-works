"""python3 site/build_single.py <chapter key> : one self-contained page for a chapter. Opens from a file, with nothing to download."""
import sys, os, re, json, base64, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); O, W = f'{R}/site/public', f'{R}/site/work'; key = sys.argv[1]; b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
h = open(f'{O}/index.html').read(); sec = re.search(rf'<section id="{key}-part".*?</section>', h, re.S).group(0); slugs = re.findall(r'href="#([\w-]+)"', sec); name = re.search(r'<h2>(.*?)</h2>', sec).group(1)
part = int(sys.argv[2]) if len(sys.argv) > 2 else 0 # 1 or 2: half a chapter, so the file stays small enough for a phone
if part: k = (len(slugs)+1)//2; keep = slugs[:k] if part == 1 else slugs[k:]; sec = re.sub(r'<a class="card" href="#([\w-]+)".*?</a>', lambda m: m.group(0) if m.group(1) in keep else '', sec, flags=re.S); slugs = keep; sec = sec.replace(f'<h2>{name}</h2>', f'<h2>{name}, part {part}</h2>'); name = f'{name}, part {part}'
T = [t for t in json.load(open(f'{O}/topics.json')) if t['slug'] in slugs]; big = {'jet-engine', 'four-stroke-engine'}
from concurrent.futures import ThreadPoolExecutor
def film(s):   # 10 pictures a second as WebP, and the sound as MP3
    d = f'{W}/film/{s}'; v = f'{O}/video/{s}.mp4'; os.makedirs(d, exist_ok=True)
    if not os.path.exists(f'{W}/film/{s}.txt') or os.path.getmtime(f'{W}/film/{s}.txt') < os.path.getmtime(v):
        import glob, io, cv2; c = cv2.VideoCapture(glob.glob(f'{R}/episodes/*-{s}/renders/{s}-short-9x16.mp4')[0]); n = 0; out = []; nxt = 0;
        while True:
            ok = c.grab()
            if not ok: break
            if n >= nxt*3: q = cv2.resize(c.retrieve()[1], (396, 704), interpolation=cv2.INTER_AREA); out.append(base64.b64encode(cv2.imencode('.webp', q, [cv2.IMWRITE_WEBP_QUALITY, 30])[1].tobytes()).decode()); nxt += 1
            n += 1
        open(f'{W}/film/{s}.txt', 'w').write(','.join(out)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vn', '-ac', '1', '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '64k', f'{W}/film/{s}.mp3'], check=True)
with ThreadPoolExecutor(2) as ex: list(ex.map(film, slugs))
E = f'{W}/single'; os.makedirs(E, exist_ok=True); [open(f'{E}/{f}', 'w').write(open(f'{R}/site/src/{f}').read()) for f in ('app.js', 'viewer.js', 'film.js')]; open(f'{E}/main.js', 'w').write("import { Film } from './film.js'; self.makeFilm = () => new Film(document.getElementById('v')); import('./app.js');"); os.makedirs(E+'/lib', exist_ok=True); open(E+'/lib/three-kit.js', 'w').write(open(f'{O}/lib/three-kit.js').read())
subprocess.run([f'{R}/node_modules/.bin/esbuild', f'{E}/main.js', '--bundle', '--format=iife', '--minify', '--target=es2019', '--charset=utf8', f'--outfile={E}/all.js', '--log-level=error'], check=True)
D = {f'img/{s}.jpg': b(f'{O}/img/{s}.jpg') for s in slugs}; D.update({f'film/{s}': open(f'{W}/film/{s}.txt').read() for s in slugs}); D.update({f'sound/{s}': b(f'{W}/film/{s}.mp3') for s in slugs}); tx = {'topics.json': json.dumps(T, ensure_ascii=False)}
if 'motor' in ' '.join(slugs) or 'four-stroke' in ' '.join(slugs): tx['scene/generic-hatchback.json'] = open(f'{O}/scene/generic-hatchback.json').read()
for s in slugs: tx[f'scene/{s}.json'] = open(f'{O}/scene/{s}.json').read()
tag = lambda k, t, v: f'<script type="{t}" data-f="{k}">{v.replace("</", "<"+chr(92)+"/")}</script>'
css = open(f'{O}/site.css').read(); css = re.sub(r'url\(lib/([\w-]+\.woff2)\)', lambda m: f'url(data:font/woff2;base64,{b(f"{O}/lib/{m.group(1)}")})', css)
h = re.sub(r'<meta name="claude:search".*?>\n', '', h).replace('<link rel="stylesheet" href="site.css">', f'<style>{css}</style>'); h = re.sub(r'<title>.*?</title>', f'<title>{name}: How our world works</title>', h); h = re.sub(r'<picture>.*?</picture>', f'<picture><img src="data:image/jpeg;base64,{b(f"{O}/img/{slugs[1]}.jpg")}" alt=""></picture>', h, flags=re.S)
h = re.sub(r'<p>We cut .*?</p>', f'<p>{name}: {len(slugs)} lessons in this file. Watch each one in about 30 seconds, then turn it around with your finger.</p>', h); h = h.replace('href="#soda-can-tab" id="start"', f'href="#{slugs[0]}" id="start"'); h = re.sub(r'<a class="plain".*?</a>', '', h); h = re.sub(r'<div class="bar">.*?</label></div>', '<div hidden><input id="find"></div>', h, flags=re.S)
i, j = h.index('<section id='), h.rindex('</section><p id="none"') if '</section><p id="none"' in h else h.index('<p id="none"'); h = h[:i]+sec+h[h.index('<p id="none"'):]; h = re.sub(r'src="img/([\w-]+)\.jpg"', lambda m: f'src="data:image/jpeg;base64,{D["img/"+m.group(1)+".jpg"]}"', h)
kit = "self.HOWW=(function(){var c={},q=function(p){return document.querySelector('script[data-f=\"'+p+'\"]')};return{text:function(p){var e=q(p);return e?e.textContent.split('<\\\\/').join('</'):null},url:function(p){var e=q(p);return e?'data:image/jpeg;base64,'+e.textContent:null}}})();"
h = h.replace('<video id="v" playsinline controls preload="none"></video>', '<canvas id="v"></canvas><div id="vctl"><button id="vp" aria-label="Play"></button><input id="vs" type="range" min="0" max="1000" value="0" aria-label="Move through the video"></div>').replace('</style>', '.vid canvas{width:100%;height:100%;object-fit:contain;display:block;position:absolute;top:0;left:0}#vctl{position:absolute;left:0;right:0;bottom:0;display:flex;gap:10px;align-items:center;padding:8px 10px;background:rgba(18,48,59,.92)}#vp{width:48px;height:44px;border:0;border-radius:7px;background:#fff;display:grid;place-items:center;flex:none}#vp::before{content:"";border:solid transparent;border-width:9px 0 9px 15px;border-left-color:var(--petrol);margin-left:3px}#vp.is::before{border:0;width:16px;height:17px;margin:0;background:linear-gradient(90deg,var(--petrol) 36%,transparent 0 64%,var(--petrol) 0)}#vs{flex:1;height:44px;margin:0;accent-color:#ff6a48}</style>', 1); h = h.replace('<script type="module" src="app.js"></script>', '\n'.join([tag(k, 'text/plain', v) for k, v in D.items()]+[tag(k, 'text/plain', v) for k, v in tx.items()])+f'\n<script>{kit}</script>\n<script>'+open(E+'/all.js').read().replace('</script', '<\\/script')+'</script>')
n = f'{R}/site/work/how-our-world-works-{key}{part or ""}.html'; open(n, 'w').write(h); print(n, round(os.path.getsize(n)/1e6, 1), 'MB', slugs)
