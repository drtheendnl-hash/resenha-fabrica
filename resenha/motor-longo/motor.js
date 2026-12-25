// Motor do vídeo longo (1920x1080). A cena chama fala('id', [planos], [sobreposições]) e o motor desenha quadro a quadro.
const W = 1920, H = 1080, FPS = 30;
const COR = { tinta: '#0C1013', painel: '#141A1F', papel: '#F2F1EA', ouro: '#FFD21F', verm: '#FF4133', verde: '#2FBF71', cinza: '#9AA3A8' };
const TIME = {
  bot: ['BOTAFOGO', '#F2F1EA'], cam: ['ATLÉTICO', '#F2F1EA'], cor: ['CORINTHIANS', '#F2F1EA'], fla: ['FLAMENGO', '#E2231A'], flu: ['FLUMINENSE', '#8A1538'], gre: ['GRÊMIO', '#1C9FDB'],
  int: ['INTER', '#E30613'], pal: ['PALMEIRAS', '#0B8F4D'], boc: ['BOCA', '#F5B400'], lan: ['LANÚS', '#8A1538'], mad: ['MADUREIRA', '#F5B400'], cru: ['CRUZEIRO', '#1F5FD0'], rem: ['REMO', '#2A4FA2'],
  ldu: ['LDU', '#F2F1EA'], est: ['ESTUDIANTES', '#E30613'], san: ['SANTOS', '#F2F1EA'], cha: ['CHAPECOENSE', '#0B8F4D'], mir: ['MIRASSOL', '#FFD21F'], tol: ['TOLUCA', '#D2122E'], mam: ['SUNDOWNS', '#FFD21F'], psg: ['PSG', '#1F3F8F'],
  BRA: ['BRASIL', '#FFD21F'], MAR: ['MARROCOS', '#C1272D'], HAI: ['HAITI', '#00209F'], ESC: ['ESCÓCIA', '#0065BD'], JAP: ['JAPÃO', '#F2F1EA'], NOR: ['NORUEGA', '#BA0C2F'], ESP: ['ESPANHA', '#F1BF00'], ARG: ['ARGENTINA', '#74ACDF'] };
const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d', { alpha: false });
c.imageSmoothingQuality = 'high';
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, k) => a + (b - a) * k;
const sai = k => 1 - Math.pow(1 - cl(k), 3), entra = k => Math.pow(cl(k), 3), meio = k => { k = cl(k); return k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const mola = k => { k = cl(k); return k >= 1 ? 1 : 1 - Math.pow(2, -9 * k) * Math.cos(k * 9); };
const p = (t, a, d = .35) => cl((t - a) / d);
const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const INTER = (px, w = 900) => `${w} ${px}px "Inter Display"`, ANTON = px => `${px}px "Anton"`;

// ---------------------------------------------------------------- imagens (fotos sob demanda; escudos e fundos borrados sempre na memória)
const cache = new Map(), ESC = {}, BOR = {};
async function pega(url) {
  if (cache.has(url)) { const b = cache.get(url); cache.delete(url); cache.set(url, b); return b; }
  const im = new Image(); im.src = url; await im.decode(); const b = await createImageBitmap(im); cache.set(url, b);
  while (cache.size > 22) { const [k, v] = cache.entries().next().value; v.close(); cache.delete(k); }
  return b;
}
const urlFoto = n => `f/${n}.jpg`, urlClipe = (n, q) => `v/${n}/${String(q).padStart(4, '0')}.jpg`;
let PRONTAS = {}; // o que o quadro atual pode usar
const foto = n => PRONTAS[n];

// ---------------------------------------------------------------- tempo: palavras e âncoras
const FALA = {}; for (const f of TP.falas) FALA[f.id] = f;
const nrm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
function em(id, q) { // número = segundos depois do começo da fala; 'palavra' ou 'palavra#2' = quando ela é dita; 'fim' = fim da fala
  const f = FALA[id]; if (q == null) return f.ini; if (typeof q === 'number') return f.ini + q; if (q === 'fim') return f.fim;
  let [w, n] = q.split('#'); n = +(n || 1); w = nrm(w); const a = f.pal.filter(x => nrm(x[2]) === w); if (!a[n - 1]) throw new Error(`${id}: não achei a palavra "${q}"`);
  return a[n - 1][0];
}
const PLANOS = [], SOBRE = [], EV = [];
const som = (t, nome, g = 1, pan = 0) => EV.push([+t.toFixed(3), nome, g, pan]);
let ultimaCap = null;
// planos: [âncora, plano]; sobreposições: [âncora início, âncora fim, desenho(t local, duração)]
function fala(id, planos, sobre = []) {
  const f = FALA[id]; if (!f) throw new Error('fala ' + id);
  for (const [q, pl] of planos) PLANOS.push({ t: em(id, q) - (q == null || q === 0 ? 0 : .06), id, ...pl });
  for (const s of sobre) SOBRE.push({ a: em(id, s[0]) - .04, b: s[1] === 'prox' ? null : s[1] === 'linha' ? -1 : em(id, s[1]) + (s[1] === 'fim' ? .12 : 0), id, d: s[2], z: s[3] || 0 });
}

// ---------------------------------------------------------------- planos de fundo
function cobre(im, fx, fy, z, x = 0, y = 0, w = W, h = H) { // preenche o retângulo mantendo o foco (fx, fy) visível
  const s = Math.max(w / im.width, h / im.height) * z, iw = im.width * s, ih = im.height * s;
  const ox = cl(w / 2 - fx * iw, w - iw, 0), oy = cl(h / 2 - fy * ih, h - ih, 0);
  c.save(); c.beginPath(); c.rect(x, y, w, h); c.clip(); c.drawImage(im, x + ox, y + oy, iw, ih); c.restore();
}
function veu(base = .72, topo = .42) {
  let g = c.createLinearGradient(0, H * .52, 0, H); g.addColorStop(0, 'rgba(8,11,14,0)'); g.addColorStop(.55, `rgba(8,11,14,${base * .62})`); g.addColorStop(1, `rgba(8,11,14,${base})`); c.fillStyle = g; c.fillRect(0, H * .52, W, H * .48);
  g = c.createLinearGradient(0, 0, 0, 230); g.addColorStop(0, `rgba(8,11,14,${topo})`); g.addColorStop(1, 'rgba(8,11,14,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 230);
}
let nMov = 0;
const MOV = ['in', 'dir', 'out', 'esq'];
// foto de tela cheia, com câmera andando; em plano longo a câmera "corta" para o rosto/lance (2º enquadramento)
function F(nome, o = {}) {
  const mov = o.mov || MOV[nMov++ % 4], fx = o.fx ?? .5, fy = o.fy ?? .38;
  return { usa: [nome], tipo: 'foto', draw(t, d) {
    const im = foto(nome); let k = cl(t / Math.max(d, .1)), z, dx = 0, f1 = fx, f2 = fy;
    const corta = o.corte !== false && d > (o.min || 3.7) && im.width >= 1100, tc = o.tc || d * .52;
    if (corta && t >= tc) { const k2 = (t - tc) / (d - tc); z = mix(o.z2 || 1.42, (o.z2 || 1.42) + .07, k2); f1 = o.fx2 ?? fx; f2 = o.fy2 ?? fy; }
    else { if (corta) k = t / tc; z = mov === 'out' ? mix(1.11, 1.03, k) : mix(1.03, 1.11, k); dx = mov === 'dir' ? mix(-.02, .02, k) : mov === 'esq' ? mix(.02, -.02, k) : 0; }
    z *= mix(o.abre || 1.045, 1, sai(t / (o.abre ? 1 : .28)));
    cobre(im, f1 + dx, f2, z * (o.z || 1));
    if (o.escuro) { c.fillStyle = `rgba(8,11,14,${o.escuro})`; c.fillRect(0, 0, W, H); }
    veu();
  } };
}
// foto inteira, sem corte, sobre ela mesma desfocada (retratos em pé e fotos pequenas)
function Q(nome, o = {}) {
  return { usa: [nome], tipo: 'quadro', draw(t, d) {
    const im = foto(nome), k = t / d; fundoB(nome, mix(1.08, 1.2, k), .5);
    const hh = o.h || 770, ww = Math.min(o.w || 1330, im.width / im.height * hh), h2 = ww * im.height / im.width, x = (o.x ?? W / 2) - ww / 2, y = (o.y ?? 505) - h2 / 2;
    const e = sai(t / .32), s = mix(.96, 1, e) * mix(1, 1.035, k); c.save(); c.translate(x + ww / 2, y + h2 / 2); c.rotate(mix(o.rot ?? -.012, 0, e)); c.scale(s, s);
    c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 60; c.shadowOffsetY = 22; c.fillStyle = '#000'; c.fillRect(-ww / 2, -h2 / 2, ww, h2); c.shadowColor = 'transparent'; c.drawImage(im, -ww / 2, -h2 / 2, ww, h2); c.restore(); veu(.6, .4);
  } };
}
// tela dividida: duas fotos com corte inclinado
function D(a, b, o = {}) {
  return { usa: [a, b], tipo: 'duplo', draw(t, d) {
    const k = t / d, e = sai(t / .4), inc = 90;
    for (const [i, n] of [a, b].entries()) {
      c.save(); c.beginPath(); const off = (1 - e) * 300 * (i ? 1 : -1);
      if (!i) { c.moveTo(0, 0); c.lineTo(W / 2 + inc - 5, 0); c.lineTo(W / 2 - inc - 5, H); c.lineTo(0, H); } else { c.moveTo(W / 2 + inc + 5, 0); c.lineTo(W, 0); c.lineTo(W, H); c.lineTo(W / 2 - inc + 5, H); }
      c.clip(); const f = (i ? o.fb : o.fa) || [.5, .35]; cobre(foto(n), f[0], f[1], mix(1.04, 1.12, k), (i ? W / 2 - inc : 0) + off, 0, W / 2 + inc, H); c.restore();
    }
    c.fillStyle = COR.ouro; c.beginPath(); c.moveTo(W / 2 + inc - 5, 0); c.lineTo(W / 2 + inc + 5, 0); c.lineTo(W / 2 - inc + 5, H); c.lineTo(W / 2 - inc - 5, H); c.fill(); veu();
  } };
}
// clipe de banco (quadros já extraídos)
function C(nome, o = {}) {
  const n = o.n, de = o.de || 0, v = o.vel || 1;
  return { tipo: 'clipe', clipe: nome, idx: t => 1 + Math.min(NCLIPE[nome] - 1, Math.max(0, Math.round((de + t * v) * FPS))), draw(t, d) {
    cobre(PRONTAS['#' + nome], .5, .5, mix(1.02, 1.07, t / d)); if (o.escuro) { c.fillStyle = `rgba(8,11,14,${o.escuro})`; c.fillRect(0, 0, W, H); } veu();
  } };
}
const fundoB = (nome, z = 1.1, esc = .62) => { cobre(BOR[nome], .5, .5, z); c.fillStyle = `rgba(9,12,15,${esc})`; c.fillRect(0, 0, W, H); };
// gráfico: fundo desfocado de uma foto + desenho por cima
const G = (nome, f, esc = .7) => ({ tipo: 'graf', draw(t, d, T) { fundoB(nome, mix(1.05, 1.18, t / d), esc); f(t, d, T); } });
// sequência rápida de fotos
const MONT = (nomes, o = {}) => ({ usa: nomes, tipo: 'mont', draw(t, d) {
  const i = Math.min(nomes.length - 1, Math.floor(t / d * nomes.length)), tl = t - i * d / nomes.length; cobre(foto(nomes[i]), (o.fx || {})[nomes[i]] ?? .5, (o.fy || {})[nomes[i]] ?? .38, mix(1.12, 1.03, sai(tl / .3)));
  c.fillStyle = `rgba(8,11,14,${o.escuro ?? .25})`; c.fillRect(0, 0, W, H); veu(); } });

// ---------------------------------------------------------------- texto e peças
function txt(s, x, y, o = {}) {
  c.save(); c.font = o.f || INTER(48); c.textAlign = o.al || 'left'; c.textBaseline = o.bl || 'alphabetic'; if (o.ls) c.letterSpacing = o.ls + 'px';
  c.globalAlpha *= o.a ?? 1; if (o.sombra !== false) { c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = o.sb ?? 16; c.shadowOffsetY = 3; }
  if (o.max) { const w = c.measureText(s).width; if (w > o.max) { c.translate(x, y); c.scale(o.max / w, o.max / w); x = 0; y = 0; } }
  c.fillStyle = o.cor || COR.papel; c.fillText(s, x, y); const w = c.measureText(s).width; c.restore(); return w;
}
const larg = (s, f, ls = 0) => { c.save(); c.font = f; if (ls) c.letterSpacing = ls + 'px'; const w = c.measureText(s).width; c.restore(); return w; };
function cx(x, y, w, h, cor, r = 6) { c.fillStyle = cor; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); }
function escudo(k, x, y, h, a = 1, cinza = false) { // centro (x, y)
  const im = ESC[k]; if (!im) { txt((TIME[k] || [k])[0].slice(0, 3), x, y + h * .15, { f: ANTON(h * .5), al: 'center' }); return; }
  const pais = k === k.toUpperCase(), s = pais ? h * .74 / im.height : Math.min(h / im.height, h * 1.05 / im.width), w = im.width * s, hh = im.height * s; c.save(); c.globalAlpha *= a; if (cinza) c.filter = 'grayscale(1) brightness(.6)';
  c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 14; c.shadowOffsetY = 4; c.drawImage(im, x - w / 2, y - hh / 2, w, hh); c.restore();
}
function taca(x, y, h, cor = COR.ouro, a = 1) { // centro da base em (x, y); altura h
  const s = h / 100; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s); c.fillStyle = cor; c.strokeStyle = cor;
  c.beginPath(); c.moveTo(-27, -100); c.lineTo(27, -100); c.bezierCurveTo(27, -62, 18, -44, 5, -40); c.lineTo(5, -22); c.lineTo(17, -13); c.lineTo(17, -11); c.lineTo(-17, -11); c.lineTo(-17, -13); c.lineTo(-5, -22); c.lineTo(-5, -40); c.bezierCurveTo(-18, -44, -27, -62, -27, -100); c.fill();
  c.beginPath(); c.roundRect(-23, -9, 46, 9, 2); c.fill(); c.lineWidth = 6; c.beginPath(); c.moveTo(-26, -91); c.bezierCurveTo(-46, -91, -44, -62, -19, -60); c.moveTo(26, -91); c.bezierCurveTo(46, -91, 44, -62, 19, -60); c.stroke(); c.restore();
}
function cartao(x, y, h, rot = .1, cor = COR.verm) { c.save(); c.translate(x, y); c.rotate(rot); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = h * .12; c.shadowOffsetY = h * .04; cx(-h * .34, -h / 2, h * .68, h, cor, h * .06); c.restore(); }

// placar grande estilo transmissão. gols: [['a'|'b', instante absoluto], ...]
function placar(a, b, gols, o = {}) {
  return (t, d, T) => {
    const e = sai(t / .35), y = (o.y || 792) + (1 - e) * 26, h = 104, A = TIME[a], B = TIME[b]; let sa = o.ia || 0, sb = o.ib || 0, ua = -9, ub = -9;
    for (const [l, q] of gols) if (T >= q) { if (l === 'a') { sa++; ua = q; } else { sb++; ub = q; } }
    c.save(); c.globalAlpha = e * cl((d - t) / .15 + (o.fica ? 1 : 0)); const f = ANTON(58), na = larg(A[0], f, 1), nb = larg(B[0], f, 1), box = 104, wa = 116 + na + 30, wb = 116 + nb + 30, lado = Math.max(wa, wb), tot = lado * 2 + box * 2 + 8, x0 = W / 2 - tot / 2;
    c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 34; c.shadowOffsetY = 10; cx(x0, y, tot, h, COR.tinta, 8); c.shadowColor = 'transparent';
    c.fillStyle = A[1]; c.fillRect(x0 + 8, y + h - 7, lado - 16, 7); c.fillStyle = B[1]; c.fillRect(x0 + tot - lado + 8, y + h - 7, lado - 16, 7);
    escudo(a, x0 + 62, y + 48, 78); txt(A[0], x0 + 116, y + 71, { f, ls: 1, sombra: false }); escudo(b, x0 + tot - 62, y + 48, 78); txt(B[0], x0 + tot - 116, y + 71, { f, ls: 1, al: 'right', sombra: false });
    for (const [i, s, u] of [[0, sa, ua], [1, sb, ub]]) { const bx = x0 + lado + i * (box + 8), q = p(T, u, .5), z = 1 + .55 * (1 - sai(q)) * (u > 0 ? 1 : 0); cx(bx, y, box, h, u > 0 && q < 1 ? COR.papel : COR.ouro, 0); c.save(); c.translate(bx + box / 2, y + h / 2); c.scale(z, z); txt(String(s), 0, 3, { f: ANTON(76), al: 'center', bl: 'middle', cor: COR.tinta, sombra: false }); c.restore(); }
    if (o.sub) { const ff = INTER(29, 800), w = larg(o.sub, ff) + 44; cx(W / 2 - w / 2, y - 56, w, 48, COR.papel, 6); txt(o.sub, W / 2, y - 22, { f: ff, al: 'center', cor: COR.tinta, sombra: false }); }
    if (o.pen && T >= o.pen[2]) { const q = sai(p(T, o.pen[2], .3)), s = `PÊNALTIS  ${o.pen[0]} x ${o.pen[1]}`, ff = ANTON(42), w = larg(s, ff, 1) + 52; c.globalAlpha *= q; cx(W / 2 - w / 2, y - 126, w, 62, COR.verm, 6); txt(s, W / 2, y - 79, { f: ff, ls: 1, al: 'center', sombra: false }); }
    c.restore();
  };
}
const golsSom = (id, lista, g = .8) => lista.map(([l, q]) => { const t = em(id, q); som(t, 'gol', g); return [l, t]; });
// tarja com o nome da pessoa (só em foto conferida)
const tarja = (nome, papel, o = {}) => (t, d) => {
  const e = sai(t / .3), y = o.y || 796, f = ANTON(72), w = larg(nome, f, 1) + 52, ff = INTER(33, 700), w2 = papel ? larg(papel, ff) + 52 : 0, x = o.dir ? W - 72 - Math.max(w, w2) : 72; c.save(); c.globalAlpha = cl((d - t) / .15 + 1);
  c.save(); c.beginPath(); c.rect(x, y - 10, Math.max(w, w2) * e, 180); c.clip(); cx(x, y, w, 88, COR.ouro, 4); txt(nome, x + 26, y + 73, { f, ls: 1, cor: COR.tinta, sombra: false }); if (papel) { const e2 = sai((t - .12) / .3); c.globalAlpha *= e2; cx(x, y + 88, w2, 56, COR.tinta, 4); txt(papel, x + 26, y + 127, { f: ff, sombra: false }); } c.restore(); c.restore();
};
// palavra de impacto
const grita = (linhas, o = {}) => (t, d) => {
  const arr = [].concat(linhas), tam = o.tam || 190, x = o.x ?? 84, y0 = o.y ?? (770 - (arr.length - 1) * tam * 1.02); c.save(); c.globalAlpha = cl(t / .06) * cl((d - t) / .15 + (o.fica ? 1 : 0));
  arr.forEach((s, i) => { const tl = t - i * (o.passo ?? .12); if (tl < 0) return; const z = 1 + .28 * (1 - sai(tl / .22)), y = y0 + i * tam * 1.04; c.save(); c.translate(x, y); if (o.rot) c.rotate(o.rot); c.scale(z, z); txt(s, 0, 0, { f: ANTON(tam), al: o.al || 'left', cor: (o.cores || [])[i] || o.cor || COR.papel, sb: 30, ls: 1, max: o.max || 1700 }); c.restore(); }); c.restore();
};
const carimbo = (s, o = {}) => (t, d) => { const z = 1 + 1.1 * (1 - sai(t / .18)), f = ANTON(o.tam || 130), w = larg(s, f, 3) + 70, h = (o.tam || 130) * 1.28; c.save(); c.globalAlpha = cl(t / .08); c.translate(o.x ?? 520, o.y ?? 700); c.rotate(o.rot ?? -.07); c.scale(z, z); cx(-w / 2, -h / 2, w, h, o.cor || COR.verm, 8); c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 5; c.strokeRect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24); txt(s, 0, h * .05, { f, ls: 3, al: 'center', bl: 'middle', sombra: false }); c.restore(); };
const cartaoSobe = (o = {}) => (t, d) => { const e = mola(t / .7); cartao(o.x ?? 1620, mix(1250, o.y ?? 470, e), o.h ?? 400, mix(.5, o.rot ?? .12, e)); };
const selo = (s, o = {}) => (t, d) => { const e = sai(t / .3), f = INTER(o.tam || 40, 800), w = larg(s, f) + 56, h = (o.tam || 40) * 1.7, x = o.x ?? 72, y = o.y ?? 830; c.save(); c.globalAlpha = e * cl((d - t) / .15 + 1); cx((o.al === 'center' ? x - w / 2 : x), y + (1 - e) * 16, w, h, o.cor || COR.papel, 6); txt(s, (o.al === 'center' ? x : x + 28), y + (1 - e) * 16 + h * .67, { f, al: o.al || 'left', cor: o.ct || COR.tinta, sombra: false }); c.restore(); };
// barras de pontos dos dois rivais (volta três vezes no vídeo)
function barras(pa, pb, o = {}) { // pa = Palmeiras, pb = Flamengo
  return (t, d) => {
    const max = o.max || 90, k = sai((t - .15) / .9); txt(o.tit || 'PONTOS NO BRASILEIRÃO', W / 2, 238, { f: INTER(44, 800), al: 'center', a: sai(t / .3) });
    [['pal', pa, 350], ['fla', pb, 590]].forEach(([q, v, y], i) => { const x = 400, wmax = 1060, w = wmax * v / max * k; escudo(q, 270, y + 80, 168, sai(t / .3)); cx(x, y, wmax * v / max + 0, 160, 'rgba(242,241,234,.08)', 6); cx(x, y, Math.max(8, w), 160, TIME[q][1], 6); txt(String(Math.round(v * k)), x + w + 34, y + 134, { f: ANTON(150) }); });
    if (o.dif && t > o.dif[1]) { const e = mola((t - o.dif[1]) / .6), s = o.dif[0]; c.save(); c.translate(1600, 830); c.scale(e, e); const f = ANTON(78), w = larg(s, f, 1) + 60; cx(-w / 2, -58, w, 112, COR.ouro, 8); txt(s, 0, 33, { f, ls: 1, al: 'center', cor: COR.tinta, sombra: false }); c.restore(); }
  };
}
// confronto: dois escudos gigantes entrando
const confronto = (a, b, o = {}) => (t, d) => {
  const e = sai(t / .45); escudo(a, mix(200, 590, e), 440, 380, e); escudo(b, mix(W - 200, W - 590, e), 440, 380, e); txt('x', W / 2, 500, { f: ANTON(170), al: 'center', cor: COR.ouro, a: sai((t - .2) / .3) });
  txt(TIME[a][0], 590, 740, { f: ANTON(84), al: 'center', a: e, ls: 1, max: 620 }); txt(TIME[b][0], W - 590, 740, { f: ANTON(84), al: 'center', a: e, ls: 1, max: 620 }); if (o.sub) { const f = INTER(40, 800), w = larg(o.sub, f) + 60, q = sai((t - .25) / .35); c.save(); c.globalAlpha = q; cx(W / 2 - w / 2, 806, w, 74, COR.papel, 6); txt(o.sub, W / 2, 857, { f, al: 'center', cor: COR.tinta, sombra: false }); c.restore(); }
};

// ---------------------------------------------------------------- moldura fixa: capítulo, marca e legenda
const MES = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ'];
function regua(y, a, b, k, al = 1) { // régua do ano, com os meses do capítulo acesos
  const x0 = 210, w = 125; c.save(); c.globalAlpha *= al; for (let i = 0; i < 12; i++) { const on = i + 1 >= a && i + 1 <= b, q = on ? sai((k - (i + 1 - a) * .05) / .35) : 0, passou = i + 1 < a; cx(x0 + i * w, y, w - 10, 12, passou ? 'rgba(255,210,31,.45)' : 'rgba(242,241,234,.24)', 3); if (q) cx(x0 + i * w, y, (w - 10) * q, 12, COR.ouro, 3); txt(MES[i], x0 + i * w + (w - 10) / 2, y + 56, { f: INTER(31, 800), al: 'center', cor: on ? COR.ouro : COR.papel, a: on ? 1 : passou ? .75 : .5 }); } c.restore();
}
function abertura(cap, t) { // cartão de capítulo
  const o = ABRE[cap.id], im = foto(o.foto), d = cap.card[1] - cap.card[0]; cobre(im, o.fx ?? .5, o.fy ?? .4, mix(1.16, 1.05, sai(t / d))); c.fillStyle = 'rgba(8,11,14,.66)'; c.fillRect(0, 0, W, H);
  const e = sai(t / .4); c.save(); c.beginPath(); c.rect(0, 250, W, 240); c.clip(); txt(cap.etiqueta, W / 2, 470 + (1 - e) * 240, { f: ANTON(cap.etiqueta.length > 14 ? 170 : 230), al: 'center', cor: COR.ouro, ls: 2, max: 1700 }); c.restore();
  const e2 = sai((t - .18) / .4); txt(cap.titulo, W / 2, 610 + (1 - e2) * 30, { f: INTER(82, 900), al: 'center', a: e2, max: 1600 }); regua(790, cap.meses[0], cap.meses[1], t - .25, sai((t - .15) / .4));
}
function moldura(cap, T) {
  if (cap.etiqueta) { const f = ANTON(38), s = cap.etiqueta, w = larg(s, f, 1) + 36; cx(64, 46, w, 58, COR.ouro, 4); txt(s, 82, 90, { f, ls: 1, cor: COR.tinta, sombra: false }); txt(cap.titulo, 64 + w + 22, 87, { f: INTER(33, 700) }); }
  txt('RESENHA FC', W - 64, 90, { f: ANTON(38), al: 'right', ls: 2, a: .92 });
}
function legenda(T) {
  const f = TP.falas.find(f => T >= f.ini - .05 && T < f.fim + .12); if (!f) return; let i = f.leg.length - 1; while (i > 0 && T < f.leg[i][0][0] - .04) i--; const g = f.leg[i], ff = INTER(54, 800), esp = larg(' ', ff); let tot = -esp; for (const w of g) tot += larg(w[2], ff) + esp;
  let x = W / 2 - tot / 2; const y = 1010, e = sai((T - (g[0][0] - .04)) / .12); c.save(); c.globalAlpha = mix(.4, 1, e); c.lineJoin = 'round'; c.font = ff;
  for (const w of g) { const lw = larg(w[2], ff), on = T >= w[0] - .02; c.strokeStyle = 'rgba(8,11,14,.92)'; c.lineWidth = 13; c.strokeText(w[2], x, y); c.fillStyle = on && T < w[1] + .06 ? COR.ouro : COR.papel; c.fillText(w[2], x, y); x += lw + esp; } c.restore();
}

// ---------------------------------------------------------------- laço de quadros
let pront = false;
function fecha() { // resolve os tempos finais dos planos e das sobreposições
  PLANOS.sort((a, b) => a.t - b.t); SOBRE.sort((a, b) => a.z - b.z || a.a - b.a);
  const capDe = t => TP.caps.find(k => t >= k.ini && t < k.fim) || TP.caps[TP.caps.length - 1];
  PLANOS.forEach((s, i) => { const k = capDe(s.t + .1), n = PLANOS[i + 1]; if (s.t < k.ini) s.t = k.ini; s.fim = n && n.t < k.fim ? n.t : k.fim; });
  PLANOS.forEach((s, i) => { const k = capDe(s.t + .1); if (i && capDe(PLANOS[i - 1].t + .1) === k) som(s.t, s.tipo === 'graf' ? 'sopro' : 'corte', s.tipo === 'graf' ? .5 : .3, i % 2 ? .4 : -.4); });
  SOBRE.forEach(s => { if (s.b === -1) { const n = PLANOS.find(q => q.t > s.a && q.id !== s.id); s.b = Math.min(n ? n.t : TP.dur, capDe(s.a + .1).fim); }
    if (s.b == null) { const n = PLANOS.find(q => q.t > s.a + .2); s.b = Math.min(n ? n.t : TP.dur, capDe(s.a + .1).fim); } });
  TP.caps.forEach(k => { if (k.card) { som(k.card[0], 'virada', 1); } });
}
async function quadro(T) {
  const cap = TP.caps.find(k => T >= k.ini - 1e-6 && T < k.fim - 1e-6) || TP.caps[TP.caps.length - 1]; PRONTAS = {};
  if (cap.card && T < cap.card[1]) { PRONTAS[ABRE[cap.id].foto] = await pega(urlFoto(ABRE[cap.id].foto)); abertura(cap, T - cap.ini); return; }
  let s = null; for (const q of PLANOS) if (q.t <= T + 1e-6) s = q; else break; if (!s || s.t < cap.ini - .01) s = PLANOS.find(q => q.t >= cap.ini - .01);
  const t = Math.max(0, T - s.t), d = s.fim - s.t; for (const n of s.usa || []) PRONTAS[n] = await pega(urlFoto(n)); if (s.clipe) PRONTAS['#' + s.clipe] = await pega(urlClipe(s.clipe, s.idx(t)));
  c.fillStyle = COR.tinta; c.fillRect(0, 0, W, H); s.draw(t, d, T);
  for (const o of SOBRE) if (T >= o.a && T < o.b) o.d(T - o.a, o.b - o.a, T);
  moldura(cap, T); legenda(T);
  const fl = p(T, cap.card ? cap.card[1] : -9, .2); if (fl < 1) { c.fillStyle = `rgba(242,241,234,${.5 * (1 - fl)})`; c.fillRect(0, 0, W, H); }
  const ap = p(T, TP.dur - .7, .65); if (ap > 0) { c.fillStyle = `rgba(0,0,0,${ap})`; c.fillRect(0, 0, W, H); }
}
async function frames(i0, n, q = .93) { const o = []; for (let i = 0; i < n; i++) { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; await quadro((i0 + i) / FPS); o.push(cv.toDataURL('image/jpeg', q)); } return o; }
async function prepara() {
  await Promise.all([document.fonts.load(INTER(40)), document.fonts.load(INTER(40, 800)), document.fonts.load(INTER(40, 700)), document.fonts.load(ANTON(40))]);
  const l = async u => { const im = new Image(); im.src = u; await im.decode(); return im; };
  await Promise.all(Object.keys(TIME).map(async k => { try { ESC[k] = await l(`esc/${k}.png`); } catch { console.log('sem escudo', k); } })); await Promise.all(Object.keys(TAM).map(async k => { BOR[k] = await l(`b/${k}.jpg`); }));
  for (const s of PLANOS) for (const n of s.usa || []) if (!TAM[n]) throw new Error('foto que não existe: ' + n); fecha(); window.PRONTO = true;
}
