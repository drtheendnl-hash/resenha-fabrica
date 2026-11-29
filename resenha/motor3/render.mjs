// Motor v3 — render: node render.mjs <pasta> [stills t1 t2 ...]
// Com <pasta>/bg.mp4 os gráficos saem em PNG transparente e vão por cima do vídeo; sem ele, quadro cheio.
// "stills" grava só alguns quadros em <pasta>/stills/ (conferência rápida antes do render completo).
import { createRequire } from 'node:module';
import { spawn, execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const dir = process.argv[2].replace(/\/?$/, '/');
const modo = process.argv[3] || 'video';
const temBg = existsSync(dir + 'bg.mp4');
const browser = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
let erros = 0;
page.on('pageerror', e => { erros++; console.log('ERRO na página:', e.message); });
if (temBg) await page.addInitScript(() => { window.OVERLAY = true; });
await page.goto('file://' + dir + 'cena.html');
await page.waitForFunction(() => window.PRONTO, null, { timeout: 30000 });
const fps = 30, fmt = temBg ? 'image/png' : 'image/jpeg';
if (modo === 'stills') {
  mkdirSync(dir + 'stills', { recursive: true });
  for (const t of process.argv.slice(4).map(Number)) {
    const [d] = await page.evaluate(([t, f]) => frames(t, 1, 30, f), [t, fmt]);
    const nome = `${dir}stills/s_${t.toFixed(2)}.jpg`;
    if (temBg) {
      const png = nome.replace('.jpg', '.png'); writeFileSync(png, Buffer.from(d.split(',')[1], 'base64'));
      execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-ss', String(t), '-i', dir + 'bg.mp4', '-i', png, '-filter_complex', '[0][1]overlay', '-frames:v', '1', nome]);
    } else writeFileSync(nome, Buffer.from(d.split(',')[1], 'base64'));
  }
} else {
  const dur = await page.evaluate(() => DUR), n = Math.ceil(dur * fps);
  const args = temBg
    ? ['-y', '-loglevel', 'error', '-i', dir + 'bg.mp4', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
       '-filter_complex', '[0:v]fps=30,format=yuv420p[b];[b][1:v]overlay=format=auto:shortest=1', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', dir + 'video_mudo.mp4']
    : ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', dir + 'video_mudo.mp4'];
  const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i += 10) {
    const k = Math.min(10, n - i);
    const arr = await page.evaluate(([t, k, fps, f]) => frames(t, k, fps, f), [i / fps, k, fps, fmt]);
    for (const d of arr) if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log('frames', n, temBg ? '(com vídeo de fundo)' : '');
}
await browser.close();
if (erros) { console.log(`${erros} erro(s) de script na cena`); process.exit(1); }
