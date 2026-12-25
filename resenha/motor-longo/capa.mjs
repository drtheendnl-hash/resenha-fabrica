// node capa.mjs <trabalho> <capa.js> <saida.jpg>
import { createRequire } from 'node:module'; import { writeFileSync, readFileSync } from 'node:fs'; import { execFileSync } from 'node:child_process';
const { chromium } = createRequire(import.meta.url)('playwright'); const [, , dir, js, out] = process.argv; const b = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security'] }); const pg = await b.newPage(); pg.on('pageerror', e => console.log('ERRO', e.message));
await pg.goto('file://' + dir.replace(/\/?$/, '/') + 'cena.html'); await pg.waitForFunction(() => window.PRONTO); await pg.addScriptTag({ content: readFileSync(js, 'utf8') }); const d = await pg.evaluate(() => capa()); writeFileSync(out + '.tmp.jpg', Buffer.from(d.split(',')[1], 'base64')); await b.close();
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', out + '.tmp.jpg', '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '3', out]); execFileSync('rm', [out + '.tmp.jpg']);
