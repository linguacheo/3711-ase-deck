/* 3-1 CoWoS-S package in 3D (three.js, bundled by esbuild into assets/cowos3d.js; see README in this folder).
 *
 * The scene lives in a <foreignObject class="c3d-fo"> inside the slide's SVG, so it scales with the chart.
 * It follows the slide's build steps (slide._step, set by steps.js):
 *   0  assembled package (fixed camera, no rotation)
 *   1  layers lift apart, one label per layer
 *   2  the camera moves in on ASE's part, WoS (C4 bumps, substrate, BGA balls), boxed by a blue frame (user, 12/10)
 * Without WebGL, in ?preview= (presenter / overview thumbnails) and in print, the flat SVG drawing
 * (g.c3d-fallback) stays visible instead. The renderer only runs while the slide is on screen.
 */
import {
  Scene, PerspectiveCamera, WebGLRenderer, Group, Mesh, InstancedMesh, SphereGeometry, PlaneGeometry, BoxGeometry,
  MeshStandardMaterial, MeshPhysicalMaterial, ShadowMaterial, DirectionalLight, HemisphereLight, Object3D, Vector3,
  Color, SRGBColorSpace, MeshBasicMaterial, LineSegments, LineBasicMaterial, EdgesGeometry, CanvasTexture, PMREMGenerator, ACESFilmicToneMapping, PCFShadowMap,
} from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { LineSegments2 } from 'three/examples/jsm/lines/LineSegments2.js';
import { LineSegmentsGeometry } from 'three/examples/jsm/lines/LineSegmentsGeometry.js';
import { LineMaterial } from 'three/examples/jsm/lines/LineMaterial.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

/* 12/09 v2: realistic look (user: "a bit rough") — polished silicon, green solder-mask substrate with gold
   pads and traces, copper micro-bumps, solder C4 bumps and BGA balls, SMD capacitors, rounded edges,
   room-light reflections and a soft contact shadow. Colours follow the real parts, not the chart palette. */
const WOS = '#1d4ed8';
const W = 1000, H = 520;              // foreignObject size, SVG user units
const reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

function webglOK() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); }
  catch (e) { return false; }
}

/* ---------- procedural textures (canvas, no image files) ---------- */
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return t;
}
function noise(g, w, h, a, n = 9000) {
  for (let i = 0; i < n; i++) {
    const v = Math.random() < .5 ? 0 : 255; g.fillStyle = `rgba(${v},${v},${v},${a * Math.random()})`;
    g.fillRect(Math.random() * w, Math.random() * h, 1.5, 1.5);
  }
}
/* substrate top: solder mask, a bare landing zone under the interposer, gold pad rings and routed traces */
function substrateTop() {
  return canvasTex(1250, 1000, (g, w, h) => {
    g.fillStyle = '#1d4a35'; g.fillRect(0, 0, w, h); noise(g, w, h, .06);
    const ix = w * .12, iy = h * .13, iw = w * .76, ih = h * .74;          // interposer footprint (7.6 x 5.6 of 10 x 8)
    g.strokeStyle = 'rgba(214,180,92,.55)'; g.lineWidth = 2.2;
    for (let k = 0; k < 70; k++) {                                          // fan-out traces from the footprint to the edge
      const side = k % 4, f = ((k * 37) % 70) / 70;
      let x0, y0, x1, y1;
      if (side === 0) { x0 = ix + f * iw; y0 = iy; x1 = x0 + (f - .5) * 60; y1 = 18; }
      else if (side === 1) { x0 = ix + f * iw; y0 = iy + ih; x1 = x0 + (f - .5) * 60; y1 = h - 18; }
      else if (side === 2) { x0 = ix; y0 = iy + f * ih; x1 = 18; y1 = y0 + (f - .5) * 50; }
      else { x0 = ix + iw; y0 = iy + f * ih; x1 = w - 18; y1 = y0 + (f - .5) * 50; }
      g.beginPath(); g.moveTo(x0, y0); g.lineTo((x0 + x1) / 2, (y0 + y1) / 2 + (side < 2 ? 0 : 0)); g.lineTo(x1, y1); g.stroke();
    }
    g.fillStyle = '#24563f'; g.fillRect(ix, iy, iw, ih);                     // landing zone
    g.fillStyle = '#c8a24e';
    for (let i = 0; i < 31; i++) for (let j = 0; j < 23; j++) {             // C4 landing pads
      g.beginPath(); g.arc(ix + 14 + i * (iw - 28) / 30, iy + 14 + j * (ih - 28) / 22, 4.5, 0, 7); g.fill();
    }
    g.fillStyle = 'rgba(200,162,78,.9)';
    for (let i = 0; i < 60; i++) { g.fillRect(14 + i * (w - 28) / 60, 6, 9, 9); g.fillRect(14 + i * (w - 28) / 60, h - 15, 9, 9); }
    g.fillStyle = 'rgba(255,255,255,.75)'; g.font = '600 22px sans-serif'; g.fillText('A1', 26, 46);
  });
}
/* laminate edge: core and build-up layers */
function laminateSide() {
  return canvasTex(512, 64, (g, w, h) => {
    const bands = ['#1d4a35', '#4a4030', '#7a6440', '#3f3628', '#6a5638', '#3f3628', '#7a6440', '#4a4030', '#1d4a35'];
    bands.forEach((c, i) => { g.fillStyle = c; g.fillRect(0, (i * h) / bands.length, w, h / bands.length + 1); });
    noise(g, w, h, .08, 1500);
  });
}
/* polished silicon: faint cross-hatch of the die seal ring and a soft reflection gradient */
function siliconTop(base, ring = true) {
  return canvasTex(512, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, base[0]); gr.addColorStop(.55, base[1]); gr.addColorStop(1, base[0]);
    g.fillStyle = gr; g.fillRect(0, 0, w, h); noise(g, w, h, .035, 4000);
    if (ring) { g.strokeStyle = 'rgba(255,255,255,.18)'; g.lineWidth = 3; g.strokeRect(10, 10, w - 20, h - 20); }
  });
}
/* interposer: silicon with a fine routing grid */
function interposerTop() {
  return canvasTex(1024, 760, (g, w, h) => {
    g.fillStyle = '#6f767f'; g.fillRect(0, 0, w, h);
    g.strokeStyle = 'rgba(60,70,82,.22)'; g.lineWidth = 1;
    for (let x = 0; x < w; x += 12) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
    for (let y = 0; y < h; y += 12) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    noise(g, w, h, .05, 6000);
  });
}

function rbox(w, h, d, mat, r = .04) {
  const m = new Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, h / 2.2)), mat);
  m.castShadow = true; m.receiveShadow = true; return m;
}
/* box with its own top texture: faces +x,-x,+y,-y,+z,-z */
function texBox(w, h, d, top, side, bottom) {
  const m = new Mesh(new BoxGeometry(w, h, d), [side, side, top, bottom, side, side]);
  m.castShadow = true; m.receiveShadow = true; return m;
}

/* a grid of spheres (bumps / balls) as one draw call */
function bumps(nx, nz, w, d, r, mat, squash = 1) {
  const mesh = new InstancedMesh(new SphereGeometry(r, 16, 12), mat, nx * nz);
  const o = new Object3D(); let k = 0;
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) {
    o.position.set(-w / 2 + (w * i) / (nx - 1), 0, -d / 2 + (d * j) / (nz - 1));
    o.scale.set(1, squash, 1); o.updateMatrix(); mesh.setMatrixAt(k++, o.matrix);
  }
  mesh.castShadow = true; return mesh;
}

function buildModel() {
  const parts = {};
  const root = new Group();
  const add = (name, obj, y) => { obj.position.y = y; obj.userData.y0 = y; parts[name] = obj; root.add(obj); return obj; };
  const solder = new MeshStandardMaterial({ color: '#d4d8de', metalness: 1, roughness: .28 });
  const copper = new MeshStandardMaterial({ color: '#c27c4a', metalness: 1, roughness: .32 });
  const silicon = (tex, tint = '#ffffff') => new MeshPhysicalMaterial({ map: tex, color: tint, metalness: .55, roughness: .2, clearcoat: .6, clearcoatRoughness: .15 });
  const siSide = new MeshStandardMaterial({ color: '#3c4148', metalness: .6, roughness: .35 });

  // BGA balls and the organic substrate
  add('balls', bumps(18, 14, 9.3, 7.3, .19, solder, .85), -.56);
  const subTop = new MeshStandardMaterial({ map: substrateTop(), roughness: .55, metalness: .1 });
  const subSide = new MeshStandardMaterial({ map: laminateSide(), roughness: .7 });
  const subBot = new MeshStandardMaterial({ color: '#1d4a35', roughness: .6 });
  const substrate = add('substrate', texBox(10, .8, 8, subTop, subSide, subBot), 0);
  parts.subMats = [subTop, subSide, subBot];
  // decoupling capacitors around the interposer
  const cap = new InstancedMesh(new RoundedBoxGeometry(.34, .16, .18, 2, .03), new MeshStandardMaterial({ color: '#9a7b55', roughness: .5 }), 24);
  const o = new Object3D(); let k = 0;
  for (let i = 0; i < 6; i++) for (const z of [-3.55, 3.55]) { o.position.set(-3.4 + i * 1.36, .48, z); o.rotation.set(0, 0, 0); o.updateMatrix(); cap.setMatrixAt(k++, o.matrix); }
  for (let i = 0; i < 6; i++) for (const x of [-4.55, 4.55]) { o.position.set(x, .48, -2.5 + i * 1); o.rotation.set(0, Math.PI / 2, 0); o.updateMatrix(); cap.setMatrixAt(k++, o.matrix); }
  cap.castShadow = true; substrate.add(cap); cap.position.y = -.0;

  add('c4', bumps(17, 13, 7, 5, .13, solder, .8), .52);
  add('interposer', texBox(7.6, .3, 5.6, silicon(interposerTop()), siSide, siSide), .79);
  add('micro', bumps(30, 22, 7, 5, .055, copper, .9), .99);

  const dies = new Group();
  const gpu = rbox(3.2, .5, 4.4, silicon(siliconTop(['#1c2026', '#3d444d'])), .05);
  gpu.position.y = .25; dies.add(gpu);
  const hbm = [];
  const hbmTop = silicon(siliconTop(['#262a30', '#474e57'], false));
  const hbmCore = new MeshStandardMaterial({ color: '#4a5058', metalness: .6, roughness: .3 });
  const hbmBond = new MeshStandardMaterial({ color: '#2f3338', roughness: .6 });
  for (const x of [-2.75, 2.75]) for (const z of [-1.2, 1.2]) {
    const stack = new Group(); stack.position.set(x, 0, z);
    for (let i = 0; i < 8; i++) {
      const layer = rbox(1.5, .065, 1.9, i === 7 ? hbmTop : (i % 2 ? hbmCore : hbmBond), .015);
      layer.position.y = .0325 + i * .075; layer.userData.i = i; stack.add(layer);
    }
    hbm.push(stack); dies.add(stack);
  }
  add('dies', dies, 1.04);
  parts.gpu = gpu; parts.hbm = hbm;
  // 12/09: step 2 frames ASE's part (WoS: C4 bumps, substrate, BGA balls) where it sits in the exploded view
  const zone = new Group();
  const zb = new BoxGeometry(10.6, 2.35, 8.6);
  const fill = new Mesh(zb, new MeshBasicMaterial({ color: WOS, transparent: true, opacity: 0, depthWrite: false }));
  const frameMat = new LineMaterial({ color: WOS, linewidth: 3.5, transparent: true, opacity: 0 });
  const frameLines = new LineSegments2(new LineSegmentsGeometry().fromEdgesGeometry(new EdgesGeometry(zb)), frameMat);
  zone.add(fill, frameLines); zone.position.y = -.02;   // bottom edge just above the ground plane
  root.add(zone);
  parts.zone = { fill: fill.material, edge: frameMat };
  return { root, parts };
}

/* vertical offset of each part, per build step */
const POSE = {
  0: { balls: 0, substrate: 0, c4: 0, interposer: 0, micro: 0, dies: 0, hbmGap: 0 },
  1: { balls: -.5, substrate: 0, c4: .5, interposer: 1.45, micro: 2.0, dies: 2.55, hbmGap: .03 },
};

/* step 2: how far the camera moves in and re-aims */
const ZOOM = { dist: 6.5, h: 1.2, x: .5, y: .5 };
const WOS_PARTS = ['c4', 'substrate', 'balls'];

const LABELS_1 = [
  ['dies', 'HBM', 'hbm'], ['gpu', 'GPU / AI Accelerator', 'gpu'], ['micro', 'Micro-bumps', 'micro'],
  ['interposer', 'Silicon interposer', 'interposer'], ['c4', 'C4 bumps', 'c4'], ['substrate', 'Package substrate', 'substrate'],
  ['balls', 'BGA balls', 'balls'],
];

function init(fo) {
  const slide = fo.closest('.slide');
  const svgEl = fo.ownerSVGElement;
  const host = fo.querySelector('.c3d-host');
  const lab = fo.querySelector('.c3d-labels');
  const lines = fo.querySelector('.c3d-lines');
  if (!slide || !host) return;

  let renderer, scene, camera, model, t0 = 0, running = false;
  const state = { explode: 0, regroup: 0, show: 0 };   // eased 0..1 values
  const anchors = {};

  function setup() {
    renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
    renderer.outputColorSpace = SRGBColorSpace;
    renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = .92;
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFShadowMap;
    renderer.setClearColor(0x000000, 0);
    host.appendChild(renderer.domElement);
    scene = new Scene();
    const pmrem = new PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture;   // studio reflections on silicon and solder
    pmrem.dispose();
    scene.environmentIntensity = .55;
    camera = new PerspectiveCamera(30, W / H, .1, 100);
    scene.add(new HemisphereLight(0xffffff, 0xc8d2e0, .5));
    const key = new DirectionalLight(0xffffff, 1.8); key.position.set(5, 12, 7); key.castShadow = true;
    key.shadow.mapSize.set(1536, 1536); key.shadow.radius = 6; key.shadow.bias = -.0004;
    Object.assign(key.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 40 });
    scene.add(key);
    const rim = new DirectionalLight(0xdbe7ff, .5); rim.position.set(-8, 4, -6); scene.add(rim);
    model = buildModel();
    model.root.position.x = -2.1;
    scene.add(model.root);
    const ground = new Mesh(new PlaneGeometry(40, 40), new ShadowMaterial({ opacity: .16 }));
    ground.rotation.x = -Math.PI / 2; ground.position.y = -1.25; ground.receiveShadow = true;
    model.root.add(ground);
    resize();
  }

  function resize() {
    if (!renderer) return;
    const scale = fo.getBoundingClientRect().width / W || 1;   // on-screen px per SVG unit
    renderer.setPixelRatio(Math.min(2, (window.devicePixelRatio || 1) * Math.max(scale, .5)));
    renderer.setSize(W, H, false);
    renderer.domElement.style.width = W + 'px'; renderer.domElement.style.height = H + 'px';
    frame.drawn = false;   // a resized canvas is blank until the next render
    if (model) model.parts.zone.edge.resolution.set(W, H);   // frame line width in CSS px
  }

  function target() { return Math.max(0, Math.min(2, slide._step | 0)); }

  function project(obj, dx, dy, dz) {
    const v = new Vector3(dx, dy, dz); obj.localToWorld(v); v.project(camera);
    return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H };
  }

  function makeLabels() {
    lab.innerHTML = ''; lines.innerHTML = '';
    for (const [, text, key] of LABELS_1) {
      const d = document.createElement('div'); d.className = 'c3d-label'; d.textContent = text; lab.appendChild(d);
      const l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); lines.appendChild(l);
      anchors[key] = { d, l };
    }
    for (const [key, html] of [['wos', '<em>ASE</em><b>WoS</b><span class="c3d-sub">Wafer-on-Substrate</span><span>outsourced by TSMC</span>']]) {
      const d = document.createElement('div'); d.className = 'c3d-group c3d-' + key; d.innerHTML = html; lab.appendChild(d);
      anchors[key] = { d };
    }
  }

  function frame(time) {
    const t = time / 1000; if (!t0) t0 = t; const dt = Math.min(.25, t - (frame.last || t)); frame.last = t;   // wall-clock easing, even at a low frame rate
    const step = target();
    const k = 1 - Math.exp(-dt * 4.5);                       // critically damped approach
    const before = [state.show, state.explode, state.regroup];
    state.show += ((1) - state.show) * k;
    state.explode += ((step >= 1 ? 1 : 0) - state.explode) * k;   // step 2 keeps the exploded view
    state.regroup += ((step === 2 ? 1 : 0) - state.regroup) * k;

    const p = model.parts;
    for (const name of ['balls', 'substrate', 'c4', 'interposer', 'micro', 'dies']) {
      p[name].position.y = p[name].userData.y0 + POSE[1][name] * state.explode;
    }
    for (const stack of p.hbm) stack.children.forEach((layer) => {
      layer.position.y = .0325 + layer.userData.i * (.075 + POSE[1].hbmGap * state.explode);
    });
    // step 2: frame ASE's WoS parts
    const hl = state.regroup;
    p.zone.fill.opacity = .06 * hl; p.zone.edge.opacity = hl;

    // camera: fixed three-quarter view from above (12/09: no rotation); lifts a little while exploded
    const sway = 0;
    const yaw = -.55 + sway, dist = 19.5 + 7.5 * state.explode - ZOOM.dist * hl, h = 3.8 + 1.9 * state.explode - ZOOM.h * hl;   // 12/09: lower viewing angle (~12° above the board)
    const look = new Vector3(-2.1 + 2.4 + 1.3 * state.explode - ZOOM.x * hl, .15 + .75 * state.explode - ZOOM.y * hl, 0);
    camera.position.set(look.x + Math.sin(yaw) * dist, look.y + h, Math.cos(yaw) * dist);
    camera.lookAt(look);
    model.root.scale.setScalar(.92 + .08 * state.show);
    // the camera is fixed (12/09), so once the parts have settled the frame is skipped
    const moving = [state.show, state.explode, state.regroup].some((v, i) => Math.abs(v - before[i]) > 1e-5) || !frame.drawn;
    if (moving) { renderer.render(scene, camera); frame.drawn = true; } else return;
    host.style.opacity = state.show.toFixed(3);

    // labels: anchor on the right edge of each part, text in a column at x≈690
    const show1 = Math.max(0, state.explode * 1.4 - .4);
    const ys = {
      hbm: project(p.hbm[3], .75, .6 + POSE[1].hbmGap * 7 * state.explode, 0),
      gpu: project(p.gpu, 1.6, .25, -2.2),
      micro: project(p.micro, 3.5, 0, 2.5), interposer: project(p.interposer, 3.8, 0, 2.8),
      c4: project(p.c4, 3.5, 0, 2.5), substrate: project(p.substrate, 5, 0, 4), balls: project(p.balls, 4.6, 0, 3.6),
    };
    const show2 = Math.max(0, state.regroup * 1.4 - .4);
    let lastY = -99, lastW = -99;
    for (const [, , key] of LABELS_1) {
      const a = anchors[key], pt = ys[key], ase = WOS_PARTS.includes(key);
      const yAll = Math.max(pt.y, lastY + 34); lastY = yAll;
      let y = yAll;
      if (ase) { const yW = Math.max(pt.y, lastW + 34); lastW = yW; y = yAll + (yW - yAll) * hl; }   // close-up: only ASE's three labels take space
      const o = (show1 * (ase ? 1 : 1 - Math.min(1, hl * 1.6))).toFixed(3);
      a.d.style.transform = `translate(740px, ${(y - 15).toFixed(1)}px)`; a.d.style.opacity = o;
      a.l.setAttribute('x1', pt.x.toFixed(1)); a.l.setAttribute('y1', pt.y.toFixed(1));
      a.l.setAttribute('x2', '732'); a.l.setAttribute('y2', y.toFixed(1)); a.l.style.opacity = o;
      a.d.classList.toggle('c3d-ase', ase && hl > .5);
    }
    lastY += (lastW - lastY) * hl;
    anchors.wos.d.style.transform = `translate(740px, ${(lastY + 40).toFixed(1)}px)`; anchors.wos.d.style.opacity = show2.toFixed(3);
  }

  function start() {
    if (running) return;
    if (!renderer) { setup(); makeLabels(); }
    resize(); running = true; t0 = 0; frame.last = 0; frame.drawn = false;
    if (target() === 0) { state.explode = 0; state.regroup = 0; state.show = 0; }
    renderer.setAnimationLoop(frame);
  }
  function stop() { if (!running) return; running = false; renderer.setAnimationLoop(null); }

  svgEl.classList.add('c3d-on');
  new MutationObserver(() => (slide.classList.contains('is-active') ? start() : stop()))
    .observe(slide, { attributes: true, attributeFilter: ['class'] });
  if (slide.classList.contains('is-active')) start();
  window.addEventListener('resize', resize);
  window.addEventListener('beforeprint', () => svgEl.classList.remove('c3d-on'));
  window.addEventListener('afterprint', () => svgEl.classList.add('c3d-on'));
}

function boot() {
  if (/[?&]preview=/.test(location.search) || !webglOK()) return;   // keep the flat drawing
  document.querySelectorAll('foreignObject.c3d-fo').forEach(init);
}
if (document.readyState !== 'loading') boot(); else document.addEventListener('DOMContentLoaded', boot);
