"""python3 build_page.py <episode> : one self-contained HTML file (models, fonts, voice and code inside)."""
import sys, os, json, base64, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); ep = sys.argv[1]; E = f'{R}/episodes/{ep}'; b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
subprocess.run([sys.executable, f'{R}/pipeline/pack.py', ep], check=True)
open(f'{R}/build/audio.js', 'w').write('export default '+json.dumps({f[:-4]: b(f'{E}/narration/audio/{f}') for f in sorted(os.listdir(f'{E}/narration/audio')) if f.endswith('.mp3')}))
subprocess.run([f'{R}/node_modules/.bin/esbuild', f'{E}/interactive/app.js', '--bundle', '--minify', '--format=iife', f'--outfile={R}/build/app.js', '--log-level=warning'], check=True)
h = open(f'{E}/interactive/index.template.html').read(); fonts = ''.join(f"@font-face{{font-family:Overpass;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b(f'{R}/assets/fonts/overpass-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (400, 600, 800))
h = h.replace('/*FONTS*/', fonts).replace('/*APP*/', open(f'{R}/build/app.js').read().replace('</script', '<\\/script')); out = f'{E}/interactive/{ep[4:]}.html'; open(out, 'w').write(h); print(out, len(h)//1024, 'KB')
