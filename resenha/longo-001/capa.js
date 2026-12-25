// capa do vídeo (1920x1080, reduzida depois para 1280x720)
async function capa() {
  const f = ['min6', 'nes2', 'res3'], foco = [[.52, .38, 1.12], [.47, .36, 1.05], [.42, .3, 1.12]], b = []; for (const n of f) b.push(await pega(urlFoto(n))); const larg3 = [640, 640, 640], inc = 70; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.fillStyle = COR.tinta; c.fillRect(0, 0, W, H);
  b.forEach((im, i) => { const x0 = i * 640, x1 = x0 + 640; c.save(); c.beginPath(); c.moveTo(i ? x0 + inc + 6 : 0, 0); c.lineTo(i < 2 ? x1 + inc - 6 : W, 0); c.lineTo(i < 2 ? x1 - inc - 6 : W, H); c.lineTo(i ? x0 - inc + 6 : 0, H); c.clip(); const k = foco[i]; cobre(im, k[0], k[1], k[2], x0 - inc, 0, 640 + inc * 2, H * .86); c.restore(); });
  c.fillStyle = COR.ouro; [1, 2].forEach(i => { const x = i * 640; c.beginPath(); c.moveTo(x + inc - 6, 0); c.lineTo(x + inc + 6, 0); c.lineTo(x - inc + 6, H); c.lineTo(x - inc - 6, H); c.fill(); });
  let g = c.createLinearGradient(0, 520, 0, H); g.addColorStop(0, 'rgba(8,11,14,0)'); g.addColorStop(.5, 'rgba(8,11,14,.93)'); g.addColorStop(1, 'rgba(8,11,14,1)'); c.fillStyle = g; c.fillRect(0, 520, W, 560);
  cartao(150, 175, 230, -.14); c.save(); c.translate(150, 175); c.rotate(-.14); txt('23', 0, 8, { f: ANTON(128), al: 'center', bl: 'middle', sombra: false }); c.restore();
  txt('QUE ANO FOI ESSE?', W / 2, 1010, { f: ANTON(268), al: 'center', cor: COR.ouro, sb: 40, max: 1820 }); return cv.toDataURL('image/jpeg', .95);
}
