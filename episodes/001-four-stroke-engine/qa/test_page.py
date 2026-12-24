"""Drives the built page in headless Chrome: every tab, view, fault and challenge. Screenshots go to build/page_*.jpg"""
import sys, os, time
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); F = f'file://{R}/episodes/001-four-stroke-engine/interactive/four-stroke-engine.html'; out = []; bad = 0
def ok(n, c, v=''): global bad; bad += not c; l = f"{'PASS' if c else 'FAIL'}  {n}  [{v}]"; out.append(l); print(l, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required']); err = []
    def open_(w, h, mob=False):
        c = b.new_context(viewport={'width': w, 'height': h}, has_touch=mob); g = c.new_page(); g.on('pageerror', lambda e: err.append(str(e))); g.on('console', lambda m: err.append(m.text) if m.type == 'error' else None); g.set_default_timeout(120000); g.goto(F); g.wait_for_function('window.__app', timeout=120000); return g
    shot = lambda g, n: g.screenshot(path=f'{R}/build/page_{n}.jpg', type='jpeg', quality=88, timeout=120000); st = lambda g, e: g.evaluate('()=>{const A=window.__app;return '+e+'}')
    g = open_(1180, 720); g.wait_for_timeout(5000); shot(g, 'a_start'); ok('Page loads and the engine turns', st(g, 'A.st.theta') > 21, round(st(g, 'A.st.theta')))
    g.click('[data-tab=explore]'); 
    def settle(v): g.wait_for_function(f"()=>{{const s=window.__app.st;return s.shown==='{v}'&&(s.cut>=1||'{v}'==='full')}}")
    g.click('[data-v=side]'); settle('side'); g.wait_for_timeout(4000); shot(g, 'b_side'); g.click('[data-v=full]'); settle('full'); g.evaluate("()=>{const e=document.getElementById('ex');e.value=100;e.dispatchEvent(new Event('input'))}"); g.wait_for_function('()=>window.__app.st.exNow>.99'); g.wait_for_timeout(6000); shot(g, 'c_explode')
    g.click('[data-v=front]'); settle('front'); t0 = st(g, 'A.eng.torque'); g.click('[data-f=spark]'); ok('No-spark fault cuts torque', st(g, 'A.eng.torque') < .8*t0, g.inner_text('#fnote')); g.wait_for_timeout(1500); shot(g, 'd_fault')
    g.click('[data-f=belt]'); g.evaluate("()=>{const e=document.getElementById('slow');e.value=100;e.dispatchEvent(new Event('input'))}"); g.wait_for_function('()=>window.__app.st.belt?.hit'); g.wait_for_timeout(6000); shot(g, 'e_belt'); ok('Snapped belt ends in piston-valve contact', 'has just hit' in g.inner_text('#fnote'), g.inner_text('#fnote')[:90]); g.click('[data-f=none]')
    bx = g.locator('#cyc').bounding_box(); g.mouse.click(bx['x']+bx['width']*.6, bx['y']+60); a = st(g, 'A.C.wrap(A.st.theta)'); ok('Cycle strip sets the crank angle', abs(a-432) < 4, round(a))
    s0 = g.locator('#over').bounding_box(); g.wait_for_timeout(2500); g.mouse.click(s0['x']+s0['width']/2, s0['y']+s0['height']*.45); g.wait_for_timeout(800); ok('Tapping a part names it', g.is_visible('#card'), g.inner_text('#card b') if g.is_visible('#card') else '')
    g.click('[data-tab=challenge]'); g.click('#c1s'); g.mouse.click(bx['x']+bx['width']*336/720, bx['y']+60); g.click('#c1c'); ok('Challenge 1 accepts the right answer', 'Right' in g.inner_text('#c1r'), g.inner_text('#c1r')[:50])
    g.click('#c2s'); g.click('#c2c'); r1 = g.inner_text('#c2r'); g.evaluate("()=>{const A=window.__app;let b=[0,0];for(let k=0;k<61;k++){const t=A.C.engine({rpm:3000,throttle:1,spark:k}).torque;if(t>b[1])b=[k,t]}const e=document.getElementById('c2i');e.value=b[0];e.dispatchEvent(new Event('input'))}"); g.click('#c2c'); ok('Challenge 2: wrong then right', 'too late' in r1 and 'Tuned' in g.inner_text('#c2r'), r1[:40]+' / '+g.inner_text('#c2r')[:40])
    g.click('#c3s'); f = st(g, 'A.st.fault'); g.click(f'#c3 [data-f={f}]'); ok('Challenge 3 accepts the real fault', 'Correct' in g.inner_text('#c3r'), f)
    g.click('[data-tab=episode]'); g.click('#play'); g.wait_for_function('()=>window.__app.st.playing'); g.wait_for_timeout(9000); ok('Episode audio plays', st(g, 'A.au.currentTime') > 3, round(st(g, 'A.au.currentTime'), 1)); shot(g, 'f_episode')
    for i, t, n in ((2, 14, 'g_components'), (3, 30, 'h_mechanism'), (6, 14, 'i_future')): g.evaluate(f"()=>{{window.__app.chapter({i});window.__app.au.currentTime={t}}}"); g.wait_for_timeout(9000); shot(g, n)
    g.evaluate("()=>{const A=window.__app;A.chapter(7);A.au.currentTime=1e3}"); g.wait_for_function("()=>window.__app.st.tab==='explore'", timeout=60000); ok('Episode hands over to Explore at the end', True); g.context.close()
    m = open_(390, 844, True); m.wait_for_timeout(5000); shot(m, 'm1'); ok('No sideways scroll at 390 px', m.evaluate('document.documentElement.scrollWidth') <= 390); m.click('[data-tab=explore]'); m.click('[data-v=side]'); m.wait_for_function("()=>window.__app.st.shown==='side'&&window.__app.st.cut>=1"); m.wait_for_timeout(5000); shot(m, 'm2'); m.context.close()
    ok('No script errors', not err, '; '.join(err)[:300]); b.close()
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_report.txt'), 'w').write('\n'.join(out)+'\n'); sys.exit(bad > 0)
