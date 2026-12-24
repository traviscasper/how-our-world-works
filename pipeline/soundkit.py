"""Shared sound tools. An episode's film/sound.py makes its own effects, then calls finish(). Everything is synthesised, so there is nothing to license."""
import json, os, re, subprocess, numpy as np, soundfile as sf
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sr = 48000
class Mix:
    def __init__(s, ep, kind):
        s.ep, s.kind, s.B, s.E = ep, kind, f'{R}/build/{ep}', f'{R}/episodes/{ep}'; I = json.load(open(f'{s.B}/{kind}_info.json')); s.c, s.T = I['cues'], I['total']; s.n = int(s.T*sr); s.t = np.arange(s.n)/sr; s.noise = np.random.default_rng(3).standard_normal(s.n); s.fx = np.zeros(s.n); s.voice = np.zeros(s.n)
        for k, v in s.c.items():
            if k == 'total': continue
            a, r = sf.read(f'{R}/build/voice/{ep}/{k}.wav'); a = np.interp(np.arange(int(len(a)*sr/r))*r/sr, np.arange(len(a)), a); i = int(v['at']*sr); s.voice[i:i+len(a)] += a[:s.n-i]
    def at(s, k): return s.c[k if s.kind == 'film' else 's_'+k]['at']
    def seg(s, a, b): return np.clip((s.t-a)/(b-a), 0, 1)
    def win(s, a, b, f=.3): return np.minimum(np.clip((s.t-a)/f, 0, 1), np.clip((b-s.t)/f, 0, 1))
    def band(s, x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/sr); return np.fft.irfft(F/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4), len(x))
    def tone(s, hz, parts=((1, 1),)): ph = 2*np.pi*np.cumsum(np.broadcast_to(hz, s.n))/sr; return sum(a*np.sin(k*ph) for k, a in parts)
    def finish(s, name, chords, L=7.0):
        t, T, bed = s.t, s.T, np.zeros(s.n)
        for i in range(int(T/L)+1):
            e = s.win(i*L-1.2, (i+1)*L+1.2, 2.0); ch = chords[i % len(chords)]
            for j, f in enumerate(ch): bed += e*(np.sin(2*np.pi*f*t+j)+.35*np.sin(2*np.pi*f*2.003*t))*(.020 if j else .03)
            for j in range(8): a = i*L+j*L/8; y = np.maximum(t-a, 0); bed += (t >= a)*np.sin(2*np.pi*ch[[1, 2, 3, 2, 1, 3, 2, 3][j]]*2*y)*np.exp(-5*y)*.016
        env = np.convolve(np.abs(s.voice[::480]), np.ones(40)/40, 'same'); duck = 1-.5*np.clip(np.interp(t, np.arange(len(env))*.01, env)*9, 0, 1); mix = np.tanh((s.voice*.9+s.fx*(.45+.55*duck)+bed*duck*1.1)*np.clip((T-t)/.8, 0, 1)*.95)
        st = np.stack([mix, mix], 1); d = int(.011*sr); st[d:, 1] += .3*bed[:-d]*duck[d:]; w = f'{s.B}/{s.kind}_mix.wav'; sf.write(w, st*.9, sr); v = f'{s.B}/{s.kind}_silent.mp4'
        out = f"{s.E}/renders/{name}-{'film-1080p' if s.kind == 'film' else 'short-9x16'}.mp4"
        if os.path.exists(v): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True); print(out, os.path.getsize(out)//1024, 'KB')
        S = json.load(open(f'{s.E}/narration/scripts.json')); f = lambda x: f'{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}'; o = []; k = 0
        for key, text in S[s.kind]:
            P = [p.strip() for p in re.findall(r'[^.?]+[.?]', text)]; a = s.c[key]['at']; D = s.c[key]['end']-a; N = sum(map(len, P))
            for p in P: k += 1; b = a+D*len(p)/N; o.append(f'{k}\n{f(a)} --> {f(b)}\n{p}\n'); a = b
        open(f'{s.E}/narration/{s.kind}.srt', 'w').write('\n'.join(o))

def simple(ep, name, kind='short'):
    """Soundtrack from the 'fx' list in scripts.json. Each effect: type, from, to (cue names or 'end'), gain, f0, f1, plus dt offsets."""
    m = Mix(ep, kind); S = json.load(open(f'{m.E}/narration/scripts.json')); t = m.t; at = lambda k, d=0: (m.T if k == 'end' else m.c[k]['at'])+d
    for f in S.get('fx', []):
        a, b = at(f['from'], f.get('d0', 0)), at(f['to'], f.get('d1', 0)); g = f.get('gain', .03); f0, f1 = f.get('f0', 200), f.get('f1', f.get('f0', 200)); u = m.seg(a, b); w = m.win(a, b, f.get('fade', .4)); hz = f0+(f1-f0)*u; k = f['type']
        if k == 'hiss': m.fx += m.band(m.noise, f0, f1)*g*w
        elif k == 'whine': m.fx += m.tone(hz, ((1, 1), (2, .35), (3.01, .2), (5, .08)))*g*w
        elif k == 'hum': m.fx += m.tone(hz, ((1, .6), (2, 1), (3, .4)))*g*w
        elif k == 'chop': q = (t*f0) % 1; m.fx += m.band(m.noise, 60, 900)*np.exp(-5*q)*g*w
        elif k == 'thump': x = np.maximum(t-a, 0); m.fx += (t >= a)*(np.sin(2*np.pi*(f0*x+f0*.4*(1-np.exp(-9*x))))*np.exp(-f.get('decay', 4)*x)*g+m.band(m.noise, 80, 1600)*np.exp(-9*x)*g*.5)
        elif k == 'ticks': q = (np.maximum(t-a, 0)*f.get('rate', 4)) % 1; m.fx += np.sin(2*np.pi*hz*q/f.get('rate', 4))*np.exp(-9*q)*g*w
        elif k == 'bubbles': q = (t*f.get('rate', 9)) % 1; j = np.floor(t*f.get('rate', 9)); p = f0+(f1-f0)*((j*.618) % 1); m.fx += np.sin(2*np.pi*p*(1+.8*q)*q/f.get('rate', 9))*np.exp(-6*q)*g*w
    m.finish(name, S.get('chords', [(98, 146.83, 196, 293.66), (110, 164.81, 220, 329.63), (82.41, 123.47, 164.81, 246.94), (130.81, 196, 261.63, 329.63)]), 5.4)
if __name__ == '__main__': import sys; simple(sys.argv[1], sys.argv[1][4:])
