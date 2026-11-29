"""(motor v3: igual ao v2) Prepara a voz e os tempos. Uso: python3 prep.py <pasta> <pasta_mp3> [pausa_extra_por_trecho_json]
Corta silêncio, acelera 5%, calcula RR (início de cada trecho) e VZ (fala), injeta no cena.html."""
import json, re, subprocess, sys, pathlib
d = pathlib.Path(sys.argv[1]); src = pathlib.Path(sys.argv[2]); extra = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
(d / 'voz').mkdir(exist_ok=True)
mp3 = sorted(src.glob('*.mp3')); dur = []
for i, m in enumerate(mp3, 1):
    w = d / 'voz' / f'f{i}.wav'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(m), '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.05',
                    '-ar', '44100', '-ac', '1', str(w)], check=True)
    dur.append(float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(w)])))
R = [0.0]; V = []
for i, x in enumerate(dur):
    lead = .25 if i == 0 else .15; tail = 1.4 if i == len(dur) - 1 else .3 + extra.get(str(i), 0)
    V.append([round(R[-1] + lead, 3), round(R[-1] + lead + x, 3)]); R.append(round(R[-1] + lead + x + tail, 3))
(d / 'tempos.json').write_text(json.dumps({'R': R, 'V': V}))
s = (d / 'cena.html').read_text()
s = re.sub(r"/\*RR\*/.*?/\*FIM\*/", "/*RR*/" + json.dumps(R) + "/*FIM*/", s)
s = re.sub(r"/\*VZ\*/.*?/\*FIMVZ\*/", "/*VZ*/" + json.dumps(V) + "/*FIMVZ*/", s)
(d / 'cena.html').write_text(s); print('R =', R)
