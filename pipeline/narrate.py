"""Narration: python3 narrate.py <episode>. Synthesises every line with Kokoro (open weights, runs offline) and writes a timing file the visuals follow."""
import sys, os, json, numpy as np, soundfile as sf, subprocess, hashlib
from kokoro_onnx import Kokoro
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); ep = sys.argv[1]; N = f'{R}/episodes/{ep}/narration'; W = f"{R}/build/voice/{ep}"; os.makedirs(W, exist_ok=True)
M = os.environ.get('KOKORO_DIR', R+'/voice'); k = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin'); S = json.load(open(N+'/scripts.json'))
def say(key, text):
    p = f'{W}/{key}.wav'; h = hashlib.md5((text+S['voice']+str(S['speed'])).encode()).hexdigest(); hp = p+'.md5'
    if not (os.path.exists(hp) and open(hp).read() == h):
        a, sr = k.create(text, voice=S['voice'], speed=S['speed'], lang='en-us'); i = np.where(np.abs(a) > .006)[0]; a = a[max(0, i[0]-400):i[-1]+1600]; a = a/np.abs(a).max()*.8; sf.write(p, a, sr); open(hp, 'w').write(h)
    return len(sf.read(p)[0])/24000
T = {g: {key: round(say(key, t), 3) for key, t in S.get(g, [])} for g in ('film', 'short')}; T['episode'] = {}
os.makedirs(N+'/audio', exist_ok=True)
for c in S.get('episode', []):
    parts, seg, t = [], [], 0
    for i, line in enumerate(c['text']):
        d = say(f"ep_{c['id']}_{i}", line); a = sf.read(f"{W}/ep_{c['id']}_{i}.wav")[0]; seg.append([round(t, 3), round(d, 3)]); parts += [a, np.zeros(int(24000*.55))]; t += len(a)/24000+int(24000*.55)/24000
    sf.write(f"{W}/ch_{c['id']}.wav", np.concatenate(parts), 24000); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f"{W}/ch_{c['id']}.wav", '-af', 'loudnorm=I=-17:TP=-2', '-ar', '24000', '-ac', '1', '-b:a', '40k', f"{N}/audio/{c['id']}.mp3"], check=True)
    T['episode'][c['id']] = {'duration': round(t, 3), 'lines': seg}
json.dump(T, open(N+'/timing.json', 'w'), indent=1); print({g: round(sum(T[g].values()), 1) for g in ('film', 'short')}, 'episode', round(sum(c['duration'] for c in T['episode'].values()), 1)); print(T['film'], T['short'])
