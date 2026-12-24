"""python3 new_episode.py <number> : create episodes/NNN-slug from the template and the catalog, then build its placeholder model."""
import sys, os, json, shutil, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); c = next(e for e in json.load(open(f'{R}/catalog/episodes.json')) if e['number'] == int(sys.argv[1])); name = f"{c['number']:03d}-{c['slug']}"; D = f'{R}/episodes/{name}'
if os.path.exists(D): sys.exit(f'{D} already exists')
shutil.copytree(f'{R}/episodes/_template', D); j = json.load(open(D+'/episode.json')); j.update(number=c['number'], title=c['title'], models={'machine': c['slug']+'.glb'}); json.dump(j, open(D+'/episode.json', 'w'), indent=1)
for f in ('README.md', 'research/SOURCES.md'):
    s = open(f'{D}/{f}').read()
    for a, b in (('TITLE', c['title']), ('STATUS', c['status']), ('QUESTION', c['question']), ('MECHANISM', c['mechanism']), ('PRINCIPLE', c['principle']), ('HANDS', c['hands_on'])): s = s.replace(a, b)
    open(f'{D}/{f}', 'w').write(s)
subprocess.run([sys.executable, D+'/model/build_model.py'], check=True, stdout=subprocess.DEVNULL); print('created', name, '\nnext: python3 pipeline/render_film.py film --episode', name, '--stills 1,4')
