import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
const bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
export async function loadModel(b64gz) { const buf = await new Response(new Blob([bytes(b64gz)]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return new Promise((ok, no) => new GLTFLoader().parse(buf, '', g => ok(g.scene), no)); }
export async function loadFonts(f) { await Promise.all(Object.entries(f).map(async ([w, d]) => { const x = new FontFace('Overpass', bytes(d), { weight: w }); document.fonts.add(await x.load()); })); }
