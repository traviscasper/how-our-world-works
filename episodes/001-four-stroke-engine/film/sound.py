"""python3 film/sound.py film|short : narration on its cues, engine sound tied to crank angle, and a quiet original bed. Everything is synthesised here, so there is nothing to license."""
import sys, json, os, numpy as np, soundfile as sf, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); kind = sys.argv[1]; B = f'{R}/build/001-four-stroke-engine'; I = json.load(open(f'{B}/{kind}_info.json')); c = I['cues']; T = I['total']; sr = 48000; n = int(T*sr); t = np.arange(n)/sr; rng = np.random.default_rng(3)
voice = np.zeros(n)
for k, v in c.items():
    if k == 'total': continue
    a, r = sf.read(f'{R}/build/voice/001-four-stroke-engine/{k}.wav'); a = np.interp(np.arange(int(len(a)*sr/r))*r/sr, np.arange(len(a)), a); i = int(v['at']*sr); voice[i:i+len(a)] += a[:n-i]
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/sr); F *= 1/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4); return np.fft.irfft(F, len(x))
seg = lambda a, b: np.clip((t-a)/(b-a), 0, 1); win = lambda a, b, f=.3: np.minimum(np.clip((t-a)/f, 0, 1), np.clip((b-t)/f, 0, 1)); noise = rng.standard_normal(n); fx = np.zeros(n)
hum = np.zeros(n); ph = np.cumsum(np.full(n, 80/sr)); pulse = np.exp(-((ph % 1)*5.5)); 
road = band(noise, 60, 500)*.5+band(pulse-pulse.mean(), 40, 700)*.8
if kind == 'film': fx += road*win(0, c['job']['at']+2.2, 1.2)*.16
K = (lambda s: s) if kind == 'film' else (lambda s: 's_'+s); at = lambda s: c[K(s)]['at']
hiss = band(noise, 900, 6000); fx += hiss*.05*np.sin(np.pi*seg(at('intake'), at('compression')))**1.2
sq = seg(at('compression'), at('power')); fx += np.sin(2*np.pi*np.cumsum(70+130*sq**3)/sr)*.05*sq**2*(t < at('power'))
b0 = at('power')-.15; x = np.maximum(t-b0, 0); on = (t >= b0); fx += on*(np.sin(2*np.pi*(46*x+18*(1-np.exp(-9*x))))*np.exp(-3.2*x)*.55+band(noise, 80, 1400)*np.exp(-6*x)*.30); fx += on*hiss*np.exp(-60*x)*.12
fx += hiss*.045*np.sin(np.pi*seg(at('exhaust'), at('bank')))**1.1
u = t-at('bank')-1.0; rate = (162 if kind == 'film' else 200)/180; q = (u*rate) % 1/rate; g = (u > 0)*np.clip((T-.8-t)/1.5, 0, 1); fx += g*np.sin(2*np.pi*52*q)*np.exp(-7*q)*.17
if kind == 'short': fx += band(pulse-pulse.mean(), 40, 700)*.14*win(0, 2.6, .5)
bed = np.zeros(n); chords = [(110, 164.81, 220, 277.18), (98, 146.83, 196, 246.94), (123.47, 185, 246.94, 293.66), (92.5, 138.59, 185, 277.18)]; L = 7.5 if kind == 'film' else 5.3
for i in range(int(T/L)+1):
    e = win(i*L-1.2, (i+1)*L+1.2, 2.0)
    for j, f in enumerate(chords[i % 4]): bed += e*(np.sin(2*np.pi*f*t+j)+.35*np.sin(2*np.pi*f*2.003*t))*(.020 if j else .03)
    for j in range(8):
        s = i*L+j*L/8; y = np.maximum(t-s, 0); f = chords[i % 4][[1, 2, 3, 2, 1, 3, 2, 3][j]]*2; bed += (t >= s)*np.sin(2*np.pi*f*y)*np.exp(-5*y)*.016
env = np.convolve(np.abs(voice[::480]), np.ones(40)/40, 'same'); duck = 1-.5*np.clip(np.interp(t, np.arange(len(env))*.01, env)*9, 0, 1); mix = voice*.9+fx*(.45+.55*duck)+bed*duck*1.1; mix *= np.clip((T-t)/.8, 0, 1); mix = np.tanh(mix*.95)
st = np.stack([mix, np.roll(mix, 0)], 1); d = int(.011*sr); st[d:, 1] += .5*bed[:-d]*duck[d:]*.6; sf.write(f'{B}/{kind}_mix.wav', st*.9, sr)
E = f'{R}/episodes/001-four-stroke-engine'; out = f"{E}/renders/{'four-stroke-engine-film-1080p' if kind == 'film' else 'four-stroke-engine-short-9x16'}.mp4"
if os.path.exists(f'{B}/{kind}_silent.mp4'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{B}/{kind}_silent.mp4', '-i', f'{B}/{kind}_mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True); print(out, os.path.getsize(out)//1024, 'KB')
S = json.load(open(f'{E}/narration/scripts.json')); f = lambda s: f'{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(s*1000%1000):03d}'; o = []; k = 0
for key, text in S[kind]:
    P = [p.strip() for p in __import__('re').findall(r'[^.]+\.', text)]; a = c[key]['at']; D = c[key]['end']-a; N = sum(map(len, P))
    for p in P: k += 1; b = a+D*len(p)/N; o.append(f'{k}\n{f(a)} --> {f(b)}\n{p}\n'); a = b
open(f'{E}/narration/{kind}.srt', 'w').write('\n'.join(o))
