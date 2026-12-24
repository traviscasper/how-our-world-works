"""python3 pack.py [episode] : pack an episode's models, spec and fonts into one ES module, so its page or film runs from a single file with no network."""
import gzip, base64, json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); ep = sys.argv[1] if len(sys.argv) > 1 else '001-four-stroke-engine'; E = f'{R}/episodes/{ep}'; M = json.load(open(f'{E}/episode.json'))
raw = lambda p: open(os.path.join(R, p), 'rb').read(); b = lambda p, z=False: base64.b64encode(gzip.compress(raw(p), 9) if z else raw(p)).decode()
out = {k: b('assets/models/'+v, 1) for k, v in M['models'].items()}
out |= {'fonts': {w: b(f'assets/fonts/overpass-latin-{w}-normal.woff2') for w in (400, 600, 800)}, 'spec': json.load(open(f"{E}/{M['spec']}")), 'tokens': json.load(open(f'{R}/brand/tokens.json')), 'title': M['title']}
out |= {k: json.load(open(f'{E}/{v}')) for k, v in M.get('data', {}).items()}
os.makedirs(f'{R}/build', exist_ok=True); open(f'{R}/build/assets.js', 'w').write('export default '+json.dumps(out)); print('assets.js', os.path.getsize(f'{R}/build/assets.js')//1024, 'KB')
