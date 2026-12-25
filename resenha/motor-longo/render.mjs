// node render.mjs <trabalho> stills t1 t2 ... | video c0 c1 ... | eventos
import { createRequire } from 'node:module'; import { spawn } from 'node:child_process'; import { mkdirSync, writeFileSync, renameSync, existsSync, readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright'); const dir = process.argv[2].replace(/\/?$/, '/'), modo = process.argv[3], args = process.argv.slice(4);
const b = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security'] }); const pg = await b.newPage({ viewport: { width: 640, height: 360 } }); let erros = 0;
pg.on('pageerror', e => { erros++; console.log('ERRO na página:', e.message, (e.stack || '').split('\n')[1]); }); pg.on('console', m => console.log('  página:', m.text())); await pg.goto('file://' + dir + 'cena.html');
try { await pg.waitForFunction(() => window.PRONTO, null, { timeout: 60000 }); } catch { console.log('a página não ficou pronta'); await b.close(); process.exit(1); }
const TP = JSON.parse(readFileSync(dir + 'tempos.json')); const buf = d => Buffer.from(d.split(',')[1], 'base64');
if (modo === 'eventos') { writeFileSync(dir + 'eventos.json', JSON.stringify(await pg.evaluate(() => EV))); console.log('eventos ok'); }
if (modo === 'stills') { mkdirSync(dir + 'stills', { recursive: true }); for (const t of args) { const [d] = await pg.evaluate(i => frames(i, 1), Math.round(t * 30)); writeFileSync(`${dir}stills/${(+t).toFixed(1).padStart(6, '0')}.jpg`, buf(d)); } }
if (modo === 'meios') { const l = await pg.evaluate(() => PLANOS.map(s => [s.id, s.t, s.fim])); console.log(JSON.stringify(l)); }
if (modo === 'video') for (const id of args) {
  const k = TP.caps.find(x => x.id === id), i0 = Math.round(k.ini * 30), i1 = Math.round(k.fim * 30), fim = `${dir}seg/${id}.mp4`, tmp = `${dir}seg/tmp_${id}.mp4`; mkdirSync(dir + 'seg', { recursive: true }); if (existsSync(fim)) { console.log(id, 'já existe'); continue; } const t0 = Date.now();
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-video_track_timescale', '30000', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = i0; i < i1; i += 8) { const a = await pg.evaluate(([i, n]) => frames(i, n), [i, Math.min(8, i1 - i)]); for (const d of a) if (!ff.stdin.write(buf(d))) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); const cod = await new Promise(r => ff.on('close', r)); if (cod === 0) renameSync(tmp, fim); console.log(id, i1 - i0, 'quadros', ((Date.now() - t0) / 1000).toFixed(0) + ' s', cod ? 'FALHOU' : 'ok');
}
await b.close(); if (erros) process.exit(1);
