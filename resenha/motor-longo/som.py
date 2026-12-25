"""Som do vídeo longo: python3 som.py <roteiro> <trabalho> → mix.wav
Voz em primeiro plano, trilha gerada por código (um clima por capítulo, sem risco de direito autoral) e efeitos no tempo do vídeo."""
import importlib.util, json, pathlib, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
rot = pathlib.Path(sys.argv[1]); W = pathlib.Path(sys.argv[2])
sp = importlib.util.spec_from_file_location("roteiro", rot / "roteiro.py"); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
TP = json.loads((W / "tempos.json").read_text()); EV = json.loads((W / "eventos.json").read_text())
SR = 48000; N = int(TP["dur"] * SR); rng = np.random.default_rng(11)
sos = lambda t, f, o=2: butter(o, np.array(f) / (SR / 2), t, output="sos")
lp = lambda x, f, o=2: sosfilt(sos("low", f, o), x, axis=0); hp = lambda x, f, o=2: sosfilt(sos("high", f, o), x, axis=0); bp = lambda x, a, b: sosfilt(sos("band", [a, b]), x, axis=0)
ts = lambda n: np.arange(n) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def est(x, pan=0.): a = (np.asarray(pan) + 1) * np.pi / 4; return np.stack([x * np.cos(a) * 1.414, x * np.sin(a) * 1.414], 1)
def add(buf, t, x, g=1., pan=0.):
    i = int(round(t * SR)); x = est(x, pan) if x.ndim == 1 else x
    if i < 0: x = x[-i:]; i = 0
    if i < len(buf) and len(x): x = x[:len(buf) - i]; buf[i:i + len(x)] += g * x
def sala(seg, d, seed=3): r = np.random.default_rng(seed); n = int(seg * SR); h = r.normal(0, 1, (n, 2)) * np.exp(-ts(n) / d)[:, None]; h[:int(.014 * SR)] = 0; h = lp(hp(h, 250), 5200); return h / np.sqrt((h ** 2).sum(0))
def rev(x, h): return np.stack([fftconvolve(x[:, c], h[:, c])[:len(x)] for c in (0, 1)], 1)

# ---------------------------------------------------------------- trilha
def serra(f, n, det=0., harm=18):
    t = ts(n); f = f * (1 + det); k = np.arange(1, min(harm, int(9000 / f)) + 1); fase = rng.random(len(k)) * 6.28 * .15
    return sum(np.sin(2 * np.pi * f * q * t + p) / q for q, p in zip(k, fase)) * .6
def almofada(ms, dd, corte, a=.35, r=.6):
    n = int((dd + r) * SR); t = ts(n); e = np.minimum(1, t / a) * np.clip((dd + r - t) / r, 0, 1); o = np.zeros((n, 2))
    for m in ms:
        for lado, det in ((-.8, -.0035), (.8, .0035), (0, 0)): o += est(serra(hz(m), n, det), lado) * e[:, None] / len(ms) / 2.2
    return lp(o, corte)
def baixo(m, dd): n = int(dd * SR); t = ts(n); f = hz(m); return lp(np.sin(2 * np.pi * f * t) + .35 * serra(f, n, harm=8), 420) * np.minimum(1, t / .006) * np.minimum(1, (dd - t) / .03) * np.exp(-t / (dd * 1.6))
def corda(m, dd=.5, br=2600): n = int(dd * SR); t = ts(n); f = hz(m); return lp(serra(f, n, harm=10) * np.exp(-t * 7) + .5 * np.sin(2 * np.pi * f * t) * np.exp(-t * 4), br) * np.minimum(1, t / .003)
def tecla(m, dd=2.2): n = int(dd * SR); t = ts(n); f = hz(m); return sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * a * np.exp(-t * (1.4 + k * .9)) for k, a in ((1, 1), (2, .45), (3, .2), (4, .1), (5, .05))) * np.minimum(1, t / .004) * np.minimum(1, (dd - t) / .2)
def bumbo(f0=48, d=7): n = int(.42 * SR); t = ts(n); return np.tanh(np.sin(2 * np.pi * np.cumsum(f0 + 95 * np.exp(-t * 32)) / SR) * np.exp(-t * d) * 1.5) * .8
def palma(): n = int(.24 * SR); t = ts(n); x = bp(rng.normal(0, 1, n), 900, 4200); e = np.exp(-t * 24) + .7 * np.exp(-np.abs(t - .012) * 300) + .6 * np.exp(-np.abs(t - .024) * 300); return x * e * .55
def caixa(): n = int(.22 * SR); t = ts(n); return (hp(rng.normal(0, 1, n), 1600) * .5 + np.sin(2 * np.pi * 185 * t) * .6) * np.exp(-t * 20)
def chimbal(d=.03): n = int(.09 * SR); return hp(rng.normal(0, 1, n), 7800) * np.exp(-ts(n) / d) * .5
def tomtom(f): n = int(.6 * SR); t = ts(n); return np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-t * 18))) / SR) * np.exp(-t * 6) + lp(rng.normal(0, 1, n), 700) * np.exp(-t * 25) * .3
EST = {  # bpm, acordes (4 compassos), camadas
 "tensao": (92, [[45, 48, 52], [41, 45, 48], [43, 46, 50], [40, 44, 47]]), "marcha": (104, [[45, 48, 52], [48, 52, 55], [43, 47, 50], [41, 45, 48]]),
 "ginga": (96, [[45, 48, 52], [50, 53, 57], [43, 47, 50], [45, 48, 52]]), "triste": (72, [[45, 48, 52], [41, 45, 48], [48, 52, 55], [43, 47, 50]]), "epica": (110, [[41, 45, 48], [43, 47, 50], [45, 48, 52], [48, 52, 55]])}
SALA = sala(2.2, .55)
def trilha(nome, tom, dur):
    bpm, ac = EST[nome]; b = 60 / bpm; comp = 4 * b; n = int((dur + 1.5) * SR); mel = np.zeros((n, 2)); rit = np.zeros((n, 2)); sub = np.zeros((n, 2)); bum = []; q = 0; t = 0.
    while t < dur:
        a = [m + tom for m in ac[q % 4]]; fr = q // 4; cheio = fr % 3 != 2; r0 = a[0] - 12
        add(mel, t, almofada([a[0] + 12, a[1] + 12, a[2] + 12] + ([a[0] + 24] if fr % 2 else []), comp, {"triste": 1100, "tensao": 900}.get(nome, 1500)), .5)
        if nome == "tensao":
            for i in range(8): add(sub, t + i * b / 2, baixo(r0, b / 2 * .92), .55 if i % 4 else .75)
            for i in range(16):
                if cheio: add(rit, t + i * b / 4, chimbal(.014), .10 if i % 4 else .17, .35 if i % 2 else -.35)
            for i in (0, 2.5): bum.append(t + i * b)
            if cheio: add(rit, t + 2 * b, palma(), .34)
            for i, m in enumerate([0, 2, 1, 2, 0, 2, 1, 2]): add(mel, t + i * b / 2, corda(a[m] + 24, .45, 1900), .10, .5 if i % 2 else -.5)
        elif nome == "marcha":
            for i, d in ((0, 1.4), (1.5, .5), (2, 1.4), (3.5, .5)): add(sub, t + i * b, baixo(r0, d * b), .75)
            for i in range(4): bum.append(t + i * b) if i % 2 == 0 or cheio else None
            for i in (1, 3): add(rit, t + i * b, caixa(), .30)
            for i in range(8): add(rit, t + i * b / 2, chimbal(.02 if i % 2 == 0 else .04), .15, .3)
            if cheio:
                for i, m in enumerate([0, 1, 2, 1, 0, 2, 1, 2]): add(mel, t + i * b / 2, corda(a[m] + 24), .15, .45 if i % 2 else -.45)
        elif nome == "ginga":
            for i, d, o in ((0, .7, 0), (.75, .5, 0), (1.5, .4, 12), (2.5, .7, 0), (3.25, .5, 7)): add(sub, t + i * b, baixo(r0 + o, d * b), .75)
            for i in (0, 1.75, 2.5): bum.append(t + i * b)
            for i in (1, 3): add(rit, t + i * b, palma(), .38)
            for i in range(16): add(rit, t + (i + (.16 if i % 2 else 0)) * b / 4, chimbal(.016 if i % 4 != 2 else .05), .10 if i % 2 else .16, .3)
            if cheio:
                for i in (.5, 1.5, 2.75): [add(mel, t + i * b, corda(m + 24, .22, 2800), .10, p) for m, p in zip(a, (-.5, 0, .5))]
        elif nome == "triste":
            add(sub, t, baixo(r0, comp * .95), .5)
            for i, m in enumerate([a[0], a[1], a[2], a[1] + 12, a[2], a[1], a[2], a[0] + 12]): add(mel, t + i * b / 2, tecla(m + 24), .17, .4 if i % 2 else -.3)
            if fr >= 1: bum.append(t); add(rit, t + 2 * b, palma(), .14)
        else:  # epica
            for i in range(8): add(sub, t + i * b / 2, baixo(r0 + (12 if i in (3, 7) else 0), b / 2 * .9), .62)
            bum += [t, t + 2 * b] + ([t + b, t + 3 * b] if cheio else [])
            for i in (1, 3): add(rit, t + i * b, caixa(), .28); add(rit, t + i * b, palma(), .22)
            for i in range(8): add(rit, t + i * b / 2, chimbal(.045 if i % 2 else .018), .15, -.3)
            for i, m in enumerate([0, 2, 1, 2, 0, 2, 1, 2]): add(mel, t + i * b / 2, corda(a[m] + 24, .5, 3200), .14, .5 if i % 2 else -.5)
            if q % 4 == 3:
                for i, f in ((3, 150), (3.33, 120), (3.66, 95)): add(rit, t + i * b, tomtom(f), .35, .3 - (i - 3))
        t += comp; q += 1
    x = mel + .45 * rev(mel, SALA) + rit + .16 * rev(rit, SALA) + lp(sub, 500); g = np.ones(n)
    for k in bum:
        i = int(k * SR); m = min(int(.28 * SR), n - i)
        if m > 0: g[i:i + m] *= 1 - .38 * np.exp(-ts(m) / .09)
    x *= g[:, None]
    for k in bum: add(x, k, bumbo(), .55 if nome != "triste" else .3)
    x = hp(x[:int(dur * SR)], 32); return x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1
mus = np.zeros((N, 2))
for k in TP["caps"]:
    a, z = k["ini"], k["fim"]; e, tom = R.TRILHA[k["id"]]; x = trilha(e, tom, z - a + (.0 if k["id"] == "c11" else .25)); m = len(x); f = int(.25 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
    if k["id"] == "c0": x[:f] *= np.linspace(0, 1, f)[:, None]
    add(mus, a, x)
fl = int(3 * SR); mus[-fl:] *= (np.linspace(1, 0, fl) ** 1.3)[:, None]

# ---------------------------------------------------------------- efeitos
def torcida(dd=3.2):
    n = int(dd * SR); t = ts(n); e = np.minimum(1, t / .3) * np.exp(-np.maximum(0, t - .8) / 1.1) * np.minimum(1, (dd - t) / .4); o = np.zeros((n, 2))
    for c in (0, 1): x = rng.normal(0, 1, n); o[:, c] = (bp(x, 300, 3600) + .9 * bp(x, 550, 1150) + .4 * lp(rng.normal(0, 1, n), 180)) * e
    return o / np.abs(o).max() * .8
def ooh(dd=1.9, a=420, b=820):
    n = int(dd * SR); t = ts(n); e = np.minimum(1, t / .3) * np.minimum(1, (dd - t) / .8); s = t / dd; o = np.zeros((n, 2))
    for c in (0, 1): x = rng.normal(0, 1, n); o[:, c] = (bp(x, a, b) * (1 - s) + bp(x, a * .7, b * .68) * s + .3 * bp(x, 900, 1400)) * e
    return o / np.abs(o).max() * .7
def vaia(): n = int(2.4 * SR); t = ts(n); e = np.minimum(1, t / .35) * np.minimum(1, (2.4 - t) / .9); o = np.zeros((n, 2)); [o.__setitem__((slice(None), c), sum(bp(rng.normal(0, 1, n), f, f * 1.25) for f in (210, 330, 480)) * e) for c in (0, 1)]; return o / np.abs(o).max() * .75
def sopro(dd=.4, d=1): n = int(dd * SR); t = ts(n); s = np.sin(np.pi * t / dd); x = rng.normal(0, 1, n); return est((lp(x, 800) * (1 - s) + bp(x, 1500, 6500) * s * .7) * s ** 2 * .6, d * np.linspace(-.7, .7, n))
def impacto(): n = int(1.5 * SR); t = ts(n); return np.tanh((np.sin(2 * np.pi * np.cumsum(36 + 80 * np.exp(-t * 9)) / SR) * np.exp(-t * 3) + lp(rng.normal(0, 1, n), 1100) * np.exp(-t * 13) * .5 + hp(rng.normal(0, 1, n), 2500) * np.exp(-t * 90) * .4) * 1.5) * .8
def grave(): n = int(1.3 * SR); t = ts(n); return np.sin(2 * np.pi * np.cumsum(40 + 45 * np.exp(-t * 7)) / SR) * np.exp(-t * 2.8) * .9
def carimbo(): n = int(.5 * SR); t = ts(n); return np.tanh((np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t * 40)) / SR) * np.exp(-t * 14) + bp(rng.normal(0, 1, n), 300, 2600) * np.exp(-t * 45) * .9) * 1.6) * .8
def moeda(): n = int(.7 * SR); t = ts(n); return (np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 9) + .7 * np.sin(2 * np.pi * 1976 * t) * np.exp(-np.maximum(0, t - .06) * 7) * (t > .06)) * .35
def sobe(): n = int(.8 * SR); t = ts(n); return np.sin(2 * np.pi * np.cumsum(260 + 700 * (t / .8) ** 1.6) / SR) * np.sin(np.pi * t / .8) * .3 + hp(rng.normal(0, 1, n), 3500) * (t / .8) ** 2 * np.minimum(1, (.8 - t) / .1) * .12
def tique(): n = int(.07 * SR); t = ts(n); return np.sin(2 * np.pi * 1100 * t) * np.exp(-t * 70) * .6
def tapa(): n = int(.2 * SR); t = ts(n); return bp(rng.normal(0, 1, n), 700, 5000) * np.exp(-t * 45) * .8 + np.sin(2 * np.pi * 140 * t) * np.exp(-t * 30) * .5
def cartao(): x = np.zeros((int(.6 * SR), 2)); w = sopro(.24); x[:len(w)] += w; y = est(tapa()); i = int(.17 * SR); x[i:i + len(y)] += y; return x
def camera(): n = int(.05 * SR); k = hp(rng.normal(0, 1, n), 2800) * np.exp(-ts(n) / .007); return np.concatenate([k, np.zeros(int(.07 * SR)), k * .7])
def chute(): n = int(.3 * SR); t = ts(n); return np.tanh(np.sin(2 * np.pi * np.cumsum(70 + 180 * np.exp(-t * 45)) / SR) * np.exp(-t * 17) * 1.6 + lp(rng.normal(0, 1, n), 2500) * np.exp(-t * 60) * .5)
def defesa(): x = est(chute() * .9); y = ooh(1.1, 380, 760) * .5; o = np.zeros((len(y), 2)); o[:len(x)] += x; return o + y
def trave(): n = int(1.2 * SR); t = ts(n); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((523, 5, .5), (1187, 7, .35), (1873, 9, .22), (2711, 13, .12)))
def gol(): n = int(.9 * SR); t = ts(n); a = np.tanh(np.sin(2 * np.pi * np.cumsum(55 + 120 * np.exp(-t * 20)) / SR) * np.exp(-t * 7) * 1.5) * .7; return a + (np.sin(2 * np.pi * 784 * t) + np.sin(2 * np.pi * 1175 * t) * .7) * np.exp(-t * 8) * .16
def virada(): x = np.zeros((int(1.9 * SR), 2)); y = est(impacto()); x[:len(y)] += y; w = sopro(.5, -1); x[:len(w)] += w; return x
def corte(): return sopro(.22) * .8
sfx = np.zeros((N, 2)); FX = globals(); PICO = {"corte": .11, "sopro": .2, "sobe": .55}
for e in EV: add(sfx, e[0] - PICO.get(e[1], 0), FX[e[1]](), e[2], e[3] * .5 if len(e) > 3 else 0)
sfx += .22 * rev(sfx, sala(1.3, .3, 5))

# ---------------------------------------------------------------- voz
voz = np.zeros(N)
for f in TP["falas"]:
    _, x = wavfile.read(W / "voz" / f"{f['id']}.wav"); x = x.astype(float) / 32768; r = np.sqrt((x[np.abs(x) > .01] ** 2).mean()); x *= .13 / r  # cada fala no mesmo volume, do começo ao fim
    i = int(round(f["ini"] * SR)); k = int(.008 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); voz[i:i + len(x)] += x[:N - i]
voz = hp(voz, 85); voz += .22 * bp(voz, 2600, 6200) + .10 * lp(bp(voz, 110, 260), 260)
env = np.sqrt(np.maximum(1e-9, fftconvolve(voz ** 2, np.ones(480) / 480, "same"))); lim = .14; g = np.where(env > lim, (lim / env) ** .6, 1.); voz *= fftconvolve(g, np.ones(480) / 480, "same")
# abaixa a trilha quando há fala; segura nas pausas curtas para não "bombear"
act = np.zeros(N)
for f in TP["falas"]: act[max(0, int((f["ini"] - .12) * SR)):int((f["fim"] + .1) * SR)] = 1
for a, b in zip(TP["falas"], TP["falas"][1:]):
    if b["ini"] - a["fim"] < .6: act[int(a["fim"] * SR):int(b["ini"] * SR)] = 1
w = int(.3 * SR); act = np.convolve(np.pad(act[::480], 15, mode="edge"), np.hanning(31) / np.hanning(31).sum(), "valid"); act = np.interp(np.arange(N), np.arange(len(act)) * 480, act)
rms = lambda x: np.sqrt((x ** 2).mean()); vr = rms(voz[act > .9])
G_MUS, G_PAUSA, G_SFX = getattr(R, "MIX", (.15, .5, .62))  # trilha na fala (~-19 dB da voz), na pausa, efeitos
mus *= (vr / .1) * (G_PAUSA + (G_MUS - G_PAUSA) * act)[:, None]; sfx *= (G_SFX * (1 - .45 * act))[:, None] * (vr / .13)
print("voz %.1f dB | trilha sob a fala %.1f dB | efeitos sob a fala %.1f dB" % tuple(20 * np.log10(rms(x[act > .9])) for x in (voz, mus, sfx)))
mix = est(voz) + mus + sfx; pk = np.abs(mix).max(); mix = np.tanh(mix / pk * 1.15) / np.tanh(1.15) * .89 if pk > .89 else mix
for n, x in (("mix", mix), ("so_trilha", mus)): wavfile.write(W / f"{n}.wav", SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
