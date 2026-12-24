"""python3 film/sound.py film|short : motor whine, coil hum and gear tone, tied to what is on screen."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../pipeline'))
from soundkit import *
m = Mix('002-electric-motor', sys.argv[1]); t = m.t; at, seg, win, band, tone = m.at, m.seg, m.win, m.band, m.tone; film = m.kind == 'film'
whine = lambda hz: tone(hz, ((1, 1), (2, .35), (3.01, .2), (5, .08)))
if film: m.fx += band(m.noise, 60, 420)*.07*win(0, at('job')+1.6, 1.2)+whine(300+90*seg(0, 6))*.022*win(0, at('job')+1.6, 1.0)+whine(390-330*seg(at('cut'), at('coil')-.5))*.03*win(at('job')+.6, at('coil')-.5, .8)
else: m.fx += whine(330-280*seg(0, at('coil')))*.035*win(0, at('coil'), .25)
a, b = at('coil')+(.3 if film else .4), at('chase')-.1; m.fx += tone(100, ((1, .6), (2, 1), (3, .4)))*.045*np.abs(np.sin(2*np.pi*seg(a, b)))*win(a, b, .2)
w = 62 if film else 66; u = np.maximum(t-at('chase'), 0); steps = u*w/30*2; q = steps % 1; on = win(at('chase'), at('regen')+.6, .5)   # one soft tick each time the pattern moves on half a tooth
m.fx += on*np.sin(2*np.pi*(180+40*np.floor(steps % 3))*q/(w/15))*np.exp(-9*q)*.06+on*tone(120, ((1, .5), (2, 1)))*.012
end = at('close') if film else m.T; r = at('regen')+1.0; m.fx += whine(520-300*seg(r, end))*.030*win(r, end+.4, .5)+tone(100, ((2, 1), (4, .4)))*.014*win(r, end, .6)
if film: m.fx += whine(220+200*seg(at('close'), at('close')+4))*.018*win(at('close'), m.T-1, .9)
m.finish('electric-motor', [(98, 146.83, 196, 293.66), (110, 164.81, 220, 329.63), (82.41, 123.47, 164.81, 246.94), (130.81, 196, 261.63, 329.63)], 7.4 if film else 5.2)
