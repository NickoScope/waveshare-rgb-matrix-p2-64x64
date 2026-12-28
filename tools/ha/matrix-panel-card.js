// matrix-panel-card: the LED panel on a Home Assistant dashboard, after the virtual twin: the screen in its case, the knob under it.
// The panel does not give its picture away yet. So a screen out of the gallery is shown by its six frames (…/shots/<stem>.png), the
// night's clock as it is, and any other screen by its name and the time, in dots. Entities: tools/ha/appdaemon/matrix_monitor.py.
const W = 128, H = 64, BASE = '/local/nickoscope-matrix/shots/';
const SHOTS = ['aquarium', 'autumn', 'cannes', 'flip_dot_clock', 'flip_wall_clock', 'football_clock', 'golf_clock', 'golf_old_course', 'golf_pestovo', 'kinetic_digits_led',
  'las_vegas', 'laser_clock', 'living_ocean', 'minecraft', 'oceanarium', 'room_radar', 'showreel', 'snake_clock', 'snooker_clock', 'tetris_clock'];
const E = k => 'matrix_monitor_' + k;

class MatrixPanelCard extends HTMLElement {
  setConfig(c) { this.c = c || {}; }
  getCardSize() { return 9; }
  getGridOptions() { return { columns: 'full', min_columns: 6 }; }
  static getStubConfig() { return {}; }

  set hass(h) {
    this.h = h;
    if (!this.root) this.build();
    const s = k => h.states[k], v = k => (s(k) && !['unknown', 'unavailable'].includes(s(k).state) ? s(k).state : null);
    const page = s('sensor.' + E('page')), a = (page && page.attributes) || {};
    const n = {
      page: v('sensor.' + E('page')), on: v('binary_sensor.' + E('online')) === 'on' && a.online !== false, off: a.off === true, night: a.night === true, playing: a.playing || '',
      status: v('sensor.' + E('status')) || 'нет данных', bad: v('binary_sensor.' + E('problem')) === 'on', known: !!page && page.state !== 'unavailable',
    };
    if (JSON.stringify(n) === JSON.stringify(this.n)) return;
    const moved = !this.n || this.n.page !== n.page;
    this.n = n;
    if (moved) this.load();
    this.$('name').textContent = n.night ? 'Ночные часы' : n.page || 'Экран неизвестен';
    this.$('note').textContent = n.night ? 'страница под ними: ' + (n.page || '–') : n.playing ? '♪ ' + n.playing : this.shot ? 'вид из галереи' : '';
    const p = this.$('pill');
    p.textContent = !n.known ? 'монитор молчит' : !n.on ? 'нет связи с панелью' : n.status;
    p.className = 'pill ' + (!n.known || !n.on || n.bad ? 'bad' : 'good');
    this.draw();
  }

  $(id) { return this.root.getElementById(id); }

  build() {
    this.root = this.attachShadow({ mode: 'open' });
    this.root.innerHTML = `<style>
:host{display:block}
.stage{background:radial-gradient(120% 90% at 50% 0,#262a33,#101217 70%);border-radius:var(--ha-card-border-radius,12px);padding:clamp(14px,3vw,32px);color:#eceef5;display:grid;gap:18px;justify-items:center}
.top{width:100%;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;justify-content:space-between}
.top b{font-size:1.15rem;font-weight:600;letter-spacing:.01em}
.pill{font-size:.85rem;padding:5px 12px;border-radius:99px;max-width:100%;overflow-wrap:anywhere}
.good{background:#123524;color:#8fe3b4}.bad{background:#46191c;color:#ffb4b4}
.case{width:100%;max-width:900px;background:linear-gradient(#2c2f36,#17191e);border-radius:14px;padding:clamp(8px,1.4vw,14px);box-shadow:0 18px 46px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.09)}
canvas{display:block;width:100%;aspect-ratio:2/1;background:#050506;border-radius:4px}
.words{text-align:center;min-height:2.9em}
.words div:first-child{font-size:1.3rem;font-weight:600}
.words div:last-child{color:#a6adbd;font-size:.9rem;margin-top:2px}
.row{display:flex;align-items:center;justify-content:center;gap:clamp(12px,4vw,34px)}
button{font:inherit;color:#eceef5;background:#23262e;border:1px solid #3a3f4a;border-radius:99px;min-width:52px;height:52px;padding:0 16px;font-size:1.2rem;cursor:pointer}
button:hover{background:#2e323c}button:active{transform:translateY(1px)}
button:focus-visible{outline:2px solid #f2b21b;outline-offset:3px}
#knob{width:92px;height:92px;padding:0;position:relative;border:0;background:radial-gradient(circle at 35% 30%,#4a4f57,#202328 70%);box-shadow:0 6px 18px rgba(0,0,0,.6),inset 0 0 0 6px #2b2f35;touch-action:none}
#knob i{position:absolute;inset:0;transition:transform .16s}
#knob i::after{content:"";position:absolute;left:50%;top:11px;width:4px;height:18px;margin-left:-2px;border-radius:2px;background:#f2b21b}
.home{height:40px;font-size:.95rem}
@media (prefers-reduced-motion:reduce){#knob i{transition:none}}
</style>
<div class="stage"><div class="top"><b>NickoScope-Matrix</b><span class="pill" id="pill" role="status"></span></div>
<div class="case"><canvas id="led" width="1152" height="576" role="img"></canvas></div>
<div class="words"><div id="name"></div><div id="note"></div></div>
<div class="row"><button id="prev" aria-label="Повернуть ручку влево">‹</button><button id="knob" aria-label="Ручка: нажать; колёсико или стрелки поворачивают"><i id="turn"></i></button><button id="next" aria-label="Повернуть ручку вправо">›</button></div>
<button class="home" id="home">К часам</button></div>`;
    this.angle = 0;
    const press = k => this.h.callService('button', 'press', { entity_id: 'button.' + E(k) });
    const turn = d => { this.angle += d * 24; this.$('turn').style.transform = `rotate(${this.angle}deg)`; press(d > 0 ? 'next' : 'prev'); };
    this.$('prev').onclick = () => turn(-1);
    this.$('next').onclick = () => turn(1);
    this.$('home').onclick = () => press('home');
    this.$('knob').onclick = () => press('press');
    let spun = 0;
    this.$('knob').addEventListener('wheel', e => { e.preventDefault(); if (Date.now() - spun < 160 || !e.deltaY) return; spun = Date.now(); turn(e.deltaY > 0 ? 1 : -1); }, { passive: false });
    this.$('knob').addEventListener('keydown', e => { const d = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }[e.key]; if (d) { e.preventDefault(); turn(d); } });
    this.small = document.createElement('canvas'); this.small.width = W; this.small.height = H;
    // the gaps between the dots, once
    const k = 9, m = document.createElement('canvas'); m.width = m.height = k;
    const g = m.getContext('2d'); g.fillStyle = '#050506'; g.fillRect(0, 0, k, k); g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.arc(k / 2, k / 2, k * .43, 0, 7); g.fill();
    this.mask = m;
  }

  connectedCallback() { clearInterval(this.beat); this.beat = setInterval(() => { this.step = (this.step || 0) + 1; if (this.offsetParent !== null) this.draw(); }, 1800); }
  disconnectedCallback() { clearInterval(this.beat); }

  load() {
    const stem = (this.n.page || '').toLowerCase().replace(/[^a-z0-9]+/g, '_');
    this.shot = null;
    if (!SHOTS.includes(stem)) return;
    const i = new Image(); i.onload = () => { if (stem === (this.n.page || '').toLowerCase().replace(/[^a-z0-9]+/g, '_')) { this.shot = i; this.draw(); } };
    i.src = BASE + stem + '.png';
    this.shot = null;
  }

  draw() {
    if (!this.root || !this.n) return;
    const c = this.small.getContext('2d', { willReadFrequently: true }), n = this.n, d = new Date(), two = x => String(x).padStart(2, '0'), time = two(d.getHours()) + ':' + two(d.getMinutes());
    c.globalAlpha = 1; c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
    const text = (t, y, size, color, weight = 700) => {      // letters without half tones: a dot is lit or it is not
      const o = document.createElement('canvas'); o.width = W; o.height = H; const g = o.getContext('2d', { willReadFrequently: true });
      let s = size; do g.font = `${weight} ${s}px system-ui,sans-serif`; while (g.measureText(t).width > W - 4 && --s > 6);
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; g.fillText(t, W / 2, y);
      const p = g.getImageData(0, 0, W, H).data; c.fillStyle = color;
      for (let i = 0; i < W * H; i++) if (p[i * 4 + 3] > 120) c.fillRect(i % W, i / W | 0, 1, 1);
    };
    let alt = 'Экран панели: ' + (n.page || 'неизвестен');
    if (!n.known || !n.on) { text('НЕТ СВЯЗИ', 32, 17, '#ff4040'); alt = 'Нет связи с панелью'; }
    else if (n.off) alt = 'Экран панели выключен';
    else if (n.night) { text(time, 28, 34, '#8c1010'); text(d.toLocaleDateString('ru', { weekday: 'short', day: 'numeric', month: 'long' }), 54, 10, '#5c0c0c', 600); alt = 'Ночные часы, ' + time; }
    else if (this.shot) {
      const i = this.shot, cols = Math.round((i.width + 6) / 518), rows = Math.round((i.height + 6) / 262), f = (this.step || 0) % (cols * rows);
      c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
      c.drawImage(i, (f % cols) * 518, (f / cols | 0) * 262, 512, 256, 0, 0, W, H);
    } else { text(n.page || '…', 13, 14, '#4aa3ff'); text(time, 40, 34, '#ffb21b'); }
    const v = this.$('led'), g = v.getContext('2d');
    g.imageSmoothingEnabled = false; g.drawImage(this.small, 0, 0, v.width, v.height);
    g.fillStyle = g.createPattern(this.mask, 'repeat'); g.fillRect(0, 0, v.width, v.height);
    v.setAttribute('aria-label', alt);
  }
}
if (!customElements.get('matrix-panel-card')) customElements.define('matrix-panel-card', MatrixPanelCard);
window.customCards = window.customCards || [];
window.customCards.push({ type: 'matrix-panel-card', name: 'LED-панель NickoScope', description: 'Экран панели и её ручка' });
