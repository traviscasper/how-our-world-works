"""python3 site/build_site.py : pictures, lesson text and the page. Run after make_video.sh, export_look.py and build_scene.py."""
import os, json, re, html
from PIL import Image
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); W, O = f'{R}/site/work', f'{R}/site/public'
CH = [  # chapter key, name, the idea, topics: slug -> (short name, picture to use, the science idea in one or two sentences)
('machines', 'Simple machines', 'Levers, springs, wheels and gears: small moves that do big work.', {
 'soda-can-tab': ('Soda can tab', 2, 'Levers. Where a lever pivots decides what it does. The tab first uses its nose as the pivot to pull the rivet up, then uses the rivet as the pivot to push the door down.'),
 'key-and-pins': ('Lock and key', 1, 'Alignment. A lock is a yes or no test. Every pin must be at the right height at the same moment, or nothing moves.'),
 'zipper': ('Zipper', 2, 'Shape. The teeth hold because of their geometry, not glue or friction. They only let go when they are tilted.'),
 'escalator': ('Escalator', 1, 'Guided motion. Two wheels on two tracks set both where a step is and how it is tilted.'),
 'container-port': ('Container port', 1, 'Standard parts. When every box has the same corners, one machine can lift them all.'),
 'elevator': ('Elevator', 0, 'Balance. A counterweight does most of the lifting, so the motor only handles the difference.'),
 'tower-crane': ('Tower crane', 1, 'Hydraulics. Pushing oil into a cylinder turns a small pump into a huge, slow, steady push.')}),
('pressure', 'Pressure and flow', 'What liquids and gases do when you squeeze them, speed them up or let them settle.', {
 'gas-pump-nozzle': ('Gas pump', 1, 'The Venturi effect. When a fluid speeds up through a narrow place, its pressure drops, and that makes suction.'),
 'ballpoint-pen': ('Ballpoint pen', 1, 'Viscosity. Thick liquids resist flowing. That is why the ink stays put until the ball carries it out.'),
 'canal-lock': ('Canal lock', 1, 'Water finds its own level. Connect two pools and they even out, with no pump needed.'),
 'toilet-siphon': ('Toilet', 1, 'The siphon. Once a bent pipe is full, water falling down the far side pulls the rest over the bend.'),
 'submarine': ('Submarine', 2, 'Buoyancy. An object floats if it weighs less than the water it pushes aside, and sinks if it weighs more.'),
 'fish-ladder': ('Fish ladder', 1, 'Small steps. A climb that is impossible all at once becomes easy as many little ones.'),
 'propeller-cavitation': ('Ship propeller', 0, 'Boiling depends on pressure. Drop the pressure low enough and even cold water turns to vapor.'),
 'geyser': ('Geyser', 1, 'Squeezed water boils hotter. Take the weight off and it can flash to steam all at once.'),
 'water-treatment': ('Clean water', 2, 'Clumping, settling and filtering. Tiny particles are made to stick together so gravity and sand can take them out.'),
 'under-the-street': ('Under the street', 2, 'Pressure and slope. Pressure can push water uphill. Without it, a pipe has to lean.'),
 'wastewater-treatment': ('Wastewater', 1, 'Biology at work. Given air, helpful microbes eat what we flush.')}),
('forces', 'Forces and motion', 'Pushes and pulls that add up, cancel out or spread over time.', {
 'sailboat': ('Sailboat', 2, 'Adding forces. The keel cancels the sideways part of the sail’s pull, and the forward part is what remains.'),
 'tilting-train': ('Tilting train', 1, 'Inertia. Things keep going straight unless something turns them. Leaning lets gravity do part of the turning.'),
 'helicopter': ('Helicopter', 2, 'Lift. A spinning blade is a wing. Changing its angle changes how hard it pulls.'),
 'icebreaker': ('Icebreaker', 2, 'Bending strength. Many materials resist crushing well but snap when bent.'),
 'tunnel-boring-machine': ('Tunnel digger', 0, 'Balanced pressure. The soil stays put when the machine pushes back as hard as the ground pushes in.'),
 'airbag': ('Airbag', 2, 'Stopping time. The longer you take to stop, the smaller the force on you.'),
 'black-box': ('Black box', 2, 'Slowing heat. Insulation does not stop heat, it delays it long enough.'),
 'building-demolition': ('Falling tower', 1, 'Gravity. A building is always being pulled down. Its columns are what hold it up.'),
 'roundabout': ('Roundabout', 2, 'Angles matter. Paths that merge gently meet slower and softer than paths that cross.'),
 'skyscraper-damper': ('Skyscraper weight', 2, 'Resonance. Things sway at their own natural beat. A weight tuned to that beat can soak up the motion.')}),
('heat', 'Heat and engines', 'Heat always flows from hot to cold. Engines put that flow to work.', {
 'heat-pump': ('Heat pump', 0, 'Moving heat. A fluid that boils when cold and condenses when squeezed can carry heat uphill, from cold air into a warm room.'),
 'bridge-joint': ('Bridge joints', 2, 'Thermal expansion. Warm steel grows a tiny bit, and over a long bridge the tiny bits add up to inches.'),
 'four-stroke-engine': ('Car engine', 0, 'Expanding gas. Burning fuel makes hot gas that wants more room, and a piston turns that push into rotation.'),
 'jet-engine': ('Jet engine', 0, 'Action and reaction. Throw air backward and you are pushed forward.'),
 'rocket-to-orbit': ('Rocket to orbit', 0, 'Orbit is falling and missing. Go sideways fast enough and the ground curves away beneath you.'),
 'mars-landing': ('Mars landing', 2, 'Drag. Thin air can stop you only if you are going very fast, so each speed needs its own brake.'),
 'nuclear-power-plant': ('Nuclear power', 2, 'Chain reactions. Splitting one atom frees particles that split more. Control how many, and you control the heat.')}),
('electric', 'Electricity and magnets', 'Moving magnets make electricity, and electricity makes magnets.', {
 'lithium-ion-battery': ('Battery', 2, 'Separated paths. Ions cross inside the battery while electrons must take the long way around, through your device.'),
 'electric-motor': ('Electric motor', 0, 'Electromagnets. Current in a coil makes a magnet you can switch, and a turning magnetic field drags the rotor along.'),
 'hydroelectric-dam': ('Hydro dam', 2, 'Stored height. Water held up high has energy, and falling through a turbine turns it into electricity.'),
 'mountain-battery': ('Mountain battery', 2, 'Stored energy. Lift something heavy and you can get most of that energy back when it falls.'),
 'wind-turbine': ('Wind turbine', 2, 'Gears trade force for speed. A slow, strong turn at the blades becomes a fast one at the generator.'),
 'grid-frequency': ('Power grid', 1, 'Balance. Power must be made at the very moment it is used, and the shared beat shows whether the two match.'),
 'maglev-train': ('Maglev train', 1, 'Magnetic levitation. Magnets can push, pull and steer without anything touching.')}),
('signals', 'Sound, light and touch', 'How machines sense the world without eyes or ears.', {
 'noise-canceling-headphones': ('Quiet headphones', 1, 'Interference. Two waves that are mirror images add up to almost nothing.'),
 'smoke-alarm': ('Smoke alarm', 2, 'Scattering. Light travels straight until something small gets in the way and bounces it aside.'),
 'touchscreen': ('Touchscreen', 2, 'Capacitance. Conductors close together share an electric field, and your finger is a conductor.'),
 'tiny-microphone': ('Tiny microphone', 1, 'Changing capacitance. Move two charged plates closer together and the charge between them shifts.'),
 'blind-landing': ('Landing in fog', 1, 'Comparing signals. If two beams sound equally strong, you are exactly between them.'),
 'folding-telescope': ('Space telescope', 2, 'Combining light. Many small mirrors work as one if they line up exactly.'),
 'contactless-card': ('Tap to pay', 1, 'Induction. A changing magnetic field makes current flow in a nearby coil, with no wires between them.'),
 'phone-location': ('Phone location', 2, 'Time is distance. Radio travels at a known speed, so a delay tells you how far away something is.'),
 'ocean-fiber': ('Ocean cable', 1, 'Reflection inside glass. Light that meets the edge at a low angle cannot get out, so it bounces along.'),
 'weather-radar': ('Weather radar', 1, 'Echoes. Their delay tells distance, their strength tells size, and their shift tells motion.'),
 'mri-scanner': ('MRI scanner', 1, 'Magnetic resonance. Hydrogen in a strong magnet answers a radio pulse with a faint radio signal of its own.')}),
('thinking', 'Machines that decide', 'Switches, sensors and rules that add up to choices.', {
 'computer-processor': ('Computer chip', 0, 'Logic from switches. A few switches wired together can answer a yes or no question. Billions can run a game.'),
 'chip-printing': ('Printing chips', 1, 'Light as a pen. The shorter the wave of light, the finer the line it can draw.'),
 'traffic-signals': ('Traffic signals', 1, 'Timing. Offset each light by the time it takes to drive there, and you make a wave of greens.'),
 'subway-spacing': ('Subway spacing', 1, 'Short circuits. Current takes the easy path, so a train on the rails can switch a light.'),
 'coin-checker': ('Coin checker', 1, 'Measuring to decide. Compare a few measurements with known values, and only a match gets through.'),
 'torn-qr-code': ('Torn QR code', 1, 'Error correction. Add extra math to a message and you can rebuild the parts that get lost.'),
 'car-key-code': ('Car key', 1, 'Shared secrets. Two sides that know the same recipe can agree on a new code each time without ever saying the recipe.'),
 'autonomous-vehicle': ('Self-driving car', 1, 'Sensing and predicting. Measure distances, build a map, guess what moves next, then plan a path.'),
 'surgical-robot': ('Surgical robot', 2, 'Motion scaling. A big, easy hand movement becomes a tiny, steady one.'),
 'ai-data-center': ('AI data center', 2, 'Energy becomes heat. Every calculation warms the chip, and that heat has to be carried away.')}),
('future', 'Ideas for tomorrow', 'Not everyday machines yet. These show how they could work.', {
 'future-flying-vehicle': ('Flying taxi', 1, 'Hovering is expensive. A wing holds you up for far less power than rotors do, once you are moving.'),
 'underwater-research-station': ('Seafloor lab', 2, 'Water pressure grows with depth. A round shell spreads that squeeze evenly.'),
 'fusion-reactor': ('Fusion', 1, 'Charged particles curve in a magnetic field, so a magnet can act as a wall that nothing touches.'),
 'healing-concrete': ('Healing concrete', 2, 'Living chemistry. Bacteria can turn food into stone.'),
 'desert-water': ('Desert water', 1, 'Holding and letting go. Cool surfaces hold water, warm ones release it.'),
 'moon-house': ('Moon house', 2, 'Shielding. Enough of almost anything, even dust, can stop radiation and small rocks.'),
 'space-elevator': ('Space elevator', 1, 'Balance in a spin. Gravity pulls the low end while the turning Earth throws the high end.')})]
TAG = {'future-flying-vehicle': 'Experimental', 'underwater-research-station': 'Imagined', 'fusion-reactor': 'Experimental', 'healing-concrete': 'Experimental', 'desert-water': 'Experimental', 'moon-house': 'Imagined', 'space-elevator': 'Imagined'}; esc = html.escape
EP = {e[4:]: e for e in os.listdir(f'{R}/episodes') if e[:3].isdigit() and os.path.exists(f'{O}/video/{e[4:]}.mp4')}; cat = {c['slug']: c for c in json.load(open(f'{R}/catalog/episodes.json'))}; T = []; nav = []; body = []
def pic(slug, k):
    im = Image.open(f'{W}/{slug}_{k}.jpg').convert('RGB')
    if slug == 'four-stroke-engine': w, h = im.size; im = im.crop((int(w*.17), int(h*.0), int(w*.87), int(h*.7)))
    im.resize((640, 480), Image.LANCZOS).save(f'{O}/img/{slug}.jpg', quality=82, optimize=True)
def part(md, h): m = re.search(rf'^## {h}.*?\n(.*?)(?=^## |\Z)', md, re.S | re.M); return m.group(1) if m else ''
for key, name, idea, tops in CH:
    cards = []
    for s, (short, k, sci) in tops.items():
        e = EP[s]; c = cat[s]; pic(s, k); info = json.load(open(f'{R}/build/{e}/short_info.json')); sc = json.load(open(f'{R}/episodes/{e}/narration/scripts.json'))['short']; md = open(f'{R}/episodes/{e}/research/SOURCES.md').read()
        steps = [[round(info['cues'][q]['at'], 2), round(info['cues'][q]['end'], 2), tx] for q, tx in sc]; notes = [re.sub(r'\s*\[\d+\]', '', l[2:]).strip() for l in part(md, 'Simplifications').splitlines() if l.startswith('- ')]
        refs = [(m.group(1).strip(' .'), m.group(2)) for l in part(md, 'References').splitlines() for m in [re.match(r'\d+\. (.*?) ?(https?://\S+)', l)] if m]
        T.append(dict(slug=s, name=short, title=c['title'], q=c['question'], ch=name, tag=TAG.get(s, ''), idea=sci, steps=steps, total=info['total'], notes=notes, refs=refs, bytes=os.path.getsize(f'{O}/scene/{s}.json')))
        cards.append(f'<a class="card" href="#{s}" data-find="{esc((short+" "+c["title"]+" "+c["question"]+" "+name+" "+sci).lower())}"><img src="img/{s}.jpg" width="640" height="480" loading="lazy" alt="{esc(short)}, cut open"><b>{esc(short)}</b>{f"<i>{TAG[s]}</i>" if s in TAG else ""}<span>{esc(c["question"])}</span></a>')
    nav.append(f'<button data-go="{key}">{esc(name)}</button>'); body.append(f'<section id="{key}-part" class="part"><h2>{esc(name)}</h2><p>{esc(idea)}</p><div class="grid">{"".join(cards)}</div></section>')
miss = set(EP)-{t['slug'] for t in T}; assert not miss, miss
open(f'{O}/topics.json', 'w').write('[\n'+',\n'.join(json.dumps(t, ensure_ascii=False, separators=(',', ':')) for t in T)+'\n]')
h = Image.open(f'{W}/hero.jpg').convert('RGB'); h.save(f'{O}/img/hero.jpg', quality=84, optimize=True); m = h.crop((330, 0, 1630, 1300)).resize((900, 900), Image.LANCZOS); m.save(f'{O}/img/hero-small.jpg', quality=82, optimize=True)
t = open(f'{R}/site/src/index.html').read().replace('<!--NAV-->', ''.join(nav)).replace('<!--PARTS-->', '\n'.join(body)).replace('{{N}}', str(len(T))); open(f'{O}/index.html', 'w').write(t)
import subprocess
ES = f'{R}/node_modules/.bin/esbuild'; [subprocess.run([ES, f'{R}/site/src/{f}', '--target=es2019', '--charset=utf8', f'--outfile={O}/{f}', '--log-level=error'], check=True) for f in ('viewer.js', 'app.js')]; open(f'{O}/site.css', 'w').write(open(f'{R}/site/src/site.css').read())   # readable code, in a form older phones understand
subprocess.run([ES, f'{R}/site/src/lib-entry.js', '--bundle', '--format=esm', '--minify', '--target=es2019', '--legal-comments=eof', f'--outfile={O}/lib/three-kit.js', '--log-level=error'], check=True)
for f in ('400', '600', '800'): open(f'{O}/lib/overpass-{f}.woff2', 'wb').write(open(f'{R}/assets/fonts/overpass-latin-{f}-normal.woff2', 'rb').read())
print(len(T), 'topics;', round(sum(os.path.getsize(os.path.join(d, f)) for d, _, F in os.walk(O) for f in F)/1e6, 1), 'MB')
