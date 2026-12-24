"""python3 new_short.py <number> : bare folder for a Short-only episode."""
import sys, os, json
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); c = next(e for e in json.load(open(f'{R}/catalog/episodes.json')) if e['number'] == int(sys.argv[1])); n = f"{c['number']:03d}-{c['slug']}"; D = f'{R}/episodes/{n}'
for d in ('model', 'film', 'narration', 'research', 'renders'): os.makedirs(f'{D}/{d}', exist_ok=True)
json.dump({'number': c['number'], 'title': c['title'], 'spec': 'spec.json', 'models': {'machine': c['slug']+'.glb'}}, open(D+'/episode.json', 'w'), indent=1); json.dump({'_note': c['question']}, open(D+'/spec.json', 'w'))
open(D+'/film/film.js', 'w').write("import { run } from '../../../kit/short-runner.js'; import timing from '../narration/timing.json'; import scripts from '../narration/scripts.json'; import ep from './scene.js'; run(ep, timing, scripts);\n"); print(n)
