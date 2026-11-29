"""Motor v3 — mixa voz + trilha + ambiente de estádio + efeitos, em ESTÉREO. Uso: python3 mix.py <pasta> <estilo>
Lê <pasta>/tempos.json {R,V}, <pasta>/eventos.json [[t, "efeito", ganho(, pan)], ...] e <pasta>/cortes.json (do fundo.py);
voz em <pasta>/voz/fN.wav. Estilos da trilha: tensa (notícia/polêmica), epica (história), meme (cômica).
Novidades em relação ao v2:
- estéreo: whoosh atravessa a tela (esq→dir), torcida e reverb abertos; voz no centro;
- ambiente de estádio (murmúrio da torcida) baixinho o vídeo todo, abaixando sob a voz;
- whoosh AUTOMÁTICO em cada troca de cena e em cada transição de clipe (sincronizado com o cortes.json);
- reverb curto nos efeitos (deixa de soar "seco/sintético"), voz com passa-alta e compressão leve;
- trilha com sidechain (abre espaço a cada bumbo), pad nas épicas, ostinato nas tensas;
- [t, "pausa", duração]: a trilha some por um instante antes de um impacto (o famoso silêncio antes da pancada);
- efeitos novos: impacto, torcida (explosão de gol), ooh (lance perdido), subida e reverso (terminam no tempo t),
  cartao, camera, coracao, apito3 (fim de jogo). Os nomes do v2 continuam valendo."""
import json, pathlib, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

d = pathlib.Path(sys.argv[1]); estilo = sys.argv[2] if len(sys.argv) > 2 else "tensa"
tm = json.loads((d / "tempos.json").read_text()); R = tm["R"]; V = tm["V"]
ev = json.loads((d / "eventos.json").read_text())
cortes = json.loads((d / "cortes.json").read_text()) if (d / "cortes.json").exists() else []
SR = 44100; DUR = R[-1]; N = int(SR * DUR); rng = np.random.default_rng(7)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); amb = np.zeros((N, 2)); voz = np.zeros(N)


def est(x, pan=0.0):
    """mono -> estéreo com pan de potência constante (pan pode ser número ou vetor de -1 a 1)."""
    a = (np.asarray(pan) + 1) * np.pi / 4
    return np.stack([x * np.cos(a) * 1.4142, x * np.sin(a) * 1.4142], 1)


def add(buf, t, x, g=1.0, pan=0.0):
    i = int(round(t * SR))
    if buf.ndim == 2 and x.ndim == 1:
        x = est(x, pan)
    if i < 0:
        x = x[-i:]; i = 0
    if i >= N or len(x) == 0:
        return
    x = x[:N - i]; buf[i:i + len(x)] += g * x


def _sos(tipo, f):
    return butter(2, np.array(f) / (SR / 2), tipo, output="sos")


def lp(x, f): return sosfilt(_sos("low", f), x, axis=0)
def hp(x, f): return sosfilt(_sos("high", f), x, axis=0)
def bp(x, a, b): return sosfilt(_sos("band", [a, b]), x, axis=0)
def ts(n): return np.arange(n) / SR


def env(n, a=.005, r=None):
    t = ts(n); e = np.minimum(1, t / a); return e * (np.exp(-t / r) if r else 1)


def tom(f, dd, forma="sin"):
    t = ts(int(dd * SR))
    return np.sin(2 * np.pi * f * t) if forma == "sin" else np.sign(np.sin(2 * np.pi * f * t))


def kick(): n = int(.35 * SR); t = ts(n); return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
def hat(): n = int(.06 * SR); return hp(rng.normal(0, 1, n), 7000) * env(n, .001, .015)
def snare(): n = int(.2 * SR); t = ts(n); return (hp(rng.normal(0, 1, n), 1500) * .7 + np.sin(2 * np.pi * 190 * t) * .5) * np.exp(-t * 22)
def clap(): n = int(.18 * SR); return hp(rng.normal(0, 1, n), 1200) * np.exp(-ts(n) * 30)


# ---------------- trilha ----------------
bpm = {"tensa": 130, "epica": 124, "meme": 118}[estilo]; beat = 60 / bpm
prog = {"tensa": [41.2, 43.65, 36.7, 49.0], "epica": [73.42, 58.27, 87.31, 65.41], "meme": [65.41, 87.31, 98.0, 87.31]}[estilo]
kb = np.zeros((N, 2)); mm = np.zeros((N, 2)); kicks = []
t = 0.0; i = 0
while t < DUR - .4:
    f = prog[(i // 4) % 4]
    if estilo == "meme":
        if i % 2 == 0: add(kb, t, kick(), .8); kicks.append(t)
        if i % 2 == 1: add(mm, t, clap(), .35, .1)
        add(mm, t + beat / 2, hat(), .12, .35)
        for h, m in ((0, 1), (.5, 2)):
            n = int(beat / 2 * SR); x = tom(f * m, beat / 2, "sq") * .4 + tom(f * m, beat / 2)
            add(mm, t + h * beat, lp(x, 600) * env(n, .003, .09), .28)
        if i % 2 == 0:
            n = int(.25 * SR); x = tom(f * 6 * (1.5 if (i // 2) % 2 else 1), .25) * np.exp(-ts(n) * 18)
            add(mm, t, x, .06, -.3)
    else:
        if i % 2 == 0: add(kb, t, kick(), .9); kicks.append(t)
        if i % 4 == 2: add(mm, t, snare(), .45, -.05)
        add(mm, t, hat(), .16 if i % 2 else .1, .3); add(mm, t + beat / 2, hat(), .1, -.3)
        for h in (0, .5):
            n = int(beat / 2 * SR); x = tom(f, beat / 2, "sq") * .45 + tom(f, beat / 2)
            add(mm, t + h * beat, lp(x, 400) * env(n, .004, .12), .3)
        if estilo == "epica" and i % 4 == 0:  # pad por compasso, levemente desafinado entre os lados (largura)
            n = int(4 * beat * SR); tt = ts(n)
            for lado, det in ((-.7, 1.0), (.7, 1.004)):
                x = sum(np.sin(2 * np.pi * f * m * det * h * tt) / h for m in (4, 5, 6) for h in (1, 2, 3)) / 9
                x = lp(x, 1400) * np.minimum(1, tt / .3) * np.minimum(1, (4 * beat - tt) / .3)
                add(mm, t, x, .055, lado)
        if estilo == "tensa":  # ostinato em colcheias, uma oitava acima
            for h in (0, .5):
                n = int(beat / 2 * SR); x = tom(f * 4, beat / 2, "sq") * .3 + tom(f * 4, beat / 2)
                add(mm, t + h * beat, lp(x, 1600) * env(n, .002, .05), .045, .4 if h else -.4)
    t += beat; i += 1
sc = np.ones(N)  # sidechain: a trilha "respira" a cada bumbo
for tk in kicks:
    a = int(tk * SR); n = min(int(.25 * SR), N - a)
    if n > 0: sc[a:a + n] *= 1 - .45 * np.exp(-ts(n) / .09)
mus = kb + mm * sc[:, None]
# pausas: a trilha some antes de um impacto
for e in ev:
    if e[1] == "pausa":
        a = int(e[0] * SR); b = min(N, int((e[0] + e[2]) * SR)); r = int(.015 * SR)
        g = np.ones(N); g[a:b] = 0
        g[max(0, a - r):a] = np.linspace(1, 0, a - max(0, a - r)); g[b:min(N, b + r * 4)] = np.linspace(0, 1, min(N, b + r * 4) - b)
        mus *= g[:, None]


# ---------------- ambiente de estádio ----------------
def ruido_lento(n, f):
    x = lp(rng.normal(0, 1, n), f); return x / (np.std(x) + 1e-9)


for c in range(2):
    x = rng.normal(0, 1, N)
    y = bp(x, 280, 1900) + .7 * bp(x, 480, 950)
    a = np.clip(.65 + .22 * ruido_lento(N, .7) + .18 * np.abs(ruido_lento(N, 5)), .2, 1.4)
    amb[:, c] = y * a
amb /= np.max(np.abs(amb)) + 1e-9


# ---------------- efeitos ----------------
def apito(dd=.35):
    n = int(dd * SR); tn = ts(n); f = 2850 + 60 * np.sin(2 * np.pi * 28 * tn)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .01) * np.minimum(1, (dd - tn) / .04) * .6
def apito3():
    return np.concatenate([apito(.25), np.zeros(int(.16 * SR)), apito(.25), np.zeros(int(.16 * SR)), apito(.8)])
def grave(): n = int(.9 * SR); tn = ts(n); return np.sin(2 * np.pi * (45 + 40 * np.exp(-tn * 8)) * tn) * np.exp(-tn * 4)
def boom():
    n = int(.8 * SR); tn = ts(n)
    return np.sin(2 * np.pi * np.cumsum(60 + 140 * np.exp(-tn * 25)) / SR) * np.exp(-tn * 5) + lp(rng.normal(0, 1, n), 900) * np.exp(-tn * 14) * .5
def impacto():
    n = int(1.4 * SR); tn = ts(n)
    sub = np.sin(2 * np.pi * np.cumsum(38 + 75 * np.exp(-tn * 9)) / SR) * np.exp(-tn * 3.2)
    clk = hp(rng.normal(0, 1, n), 2500) * np.exp(-tn * 80) * .6
    corpo = lp(rng.normal(0, 1, n), 1200) * np.exp(-tn * 12) * .55
    return np.tanh((sub + clk + corpo) * 1.6) * .85
def vineboom():
    n = int(1.2 * SR); tn = ts(n)
    x = np.sin(2 * np.pi * np.cumsum(55 + 160 * np.exp(-tn * 18)) / SR) * np.exp(-tn * 2.2)
    x += .5 * np.sin(2 * np.pi * np.cumsum(110 + 300 * np.exp(-tn * 18)) / SR) * np.exp(-tn * 3)
    return np.tanh(x * 2.2) * .8
def whoosh(dd=.45, direcao=1):
    n = int(dd * SR); x = rng.normal(0, 1, n); tn = ts(n); s = np.sin(np.pi * tn / dd)
    y = lp(x, 700) * (1 - s) + bp(x, 1800, 7500) * s * .8 + bp(x, 600, 2400) * .5
    return est(y * s ** 2 * .7, direcao * np.linspace(-.85, .85, n))
def ding(): n = int(.8 * SR); tn = ts(n); return (np.sin(2 * np.pi * 1320 * tn) + .5 * np.sin(2 * np.pi * 1980 * tn)) * np.exp(-tn * 5) * .4
def pop(): n = int(.15 * SR); tn = ts(n); return np.sin(2 * np.pi * np.cumsum(400 + 900 * tn / .15) / SR) * np.exp(-tn * 25)
def buzzer(): n = int(.6 * SR); tn = ts(n); return np.sign(np.sin(2 * np.pi * 110 * tn)) * .3 * np.minimum(1, (.6 - tn) / .05)
def tapa(): n = int(.25 * SR); tn = ts(n); return hp(rng.normal(0, 1, n), 900) * np.exp(-tn * 30) + np.sin(2 * np.pi * 120 * tn) * np.exp(-tn * 20)
def cartao():
    w = whoosh(.22, 1); x = np.zeros((len(w) + int(.25 * SR), 2)); x[:len(w)] += w * .8; x[int(.16 * SR):int(.16 * SR) + int(.25 * SR)] += est(tapa() * .9); return x
def camera():
    n = int(.05 * SR); c = hp(rng.normal(0, 1, n), 3000) * env(n, .0005, .006)
    return np.concatenate([c, np.zeros(int(.07 * SR)), c * .7]) * .8
def coracao():
    def th(f): n = int(.18 * SR); tn = ts(n); return np.sin(2 * np.pi * f * tn) * np.exp(-tn * 22)
    return np.concatenate([th(60), np.zeros(int(.12 * SR)), th(52) * .8, np.zeros(int(.3 * SR))]) * 1.2
def trombone():
    out = []
    for f, dd in ((311, .32), (293, .32), (277, .32), (261, 1.0)):
        n = int(dd * SR); tn = ts(n); vib = 1 + (.02 * np.sin(2 * np.pi * 6 * tn) if dd > .5 else 0)
        x = sum(np.sin(2 * np.pi * f * vib * m * tn) / m for m in (1, 2, 3, 4)) * np.minimum(1, tn / .03) * np.minimum(1, (dd - tn) / .06)
        out.append(lp(x, 1800))
    return np.concatenate(out) * .35
def buzina():
    n = int(.35 * SR); tn = ts(n); f = 420 + 40 * np.sin(2 * np.pi * 9 * tn)
    return np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.minimum(1, (.35 - tn) / .05) * .35
def risada():
    out = np.zeros(int(1.0 * SR))
    for k in range(5):
        n = int(.12 * SR); tn = ts(n); f = 260 - k * 12
        x = (np.sign(np.sin(2 * np.pi * f * tn)) * .4 + rng.normal(0, .3, n)) * np.sin(np.pi * tn / .12)
        i0 = int(k * .17 * SR); out[i0:i0 + n] += lp(x, 2500)
    return out * .5
def riser(dd=1.5):
    n = int(dd * SR); tn = ts(n); f = 200 + 1400 * (tn / dd) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 + hp(rng.normal(0, 1, n), 3000) * .3) * (tn / dd) ** 2
def subida(): return riser(1.3)  # termina no tempo t (ver laço)
def reverso():  # prato ao contrário, termina no tempo t
    n = int(1.0 * SR); tn = ts(n); return est(hp(rng.normal(0, 1, n), 3500) * (tn / 1.0) ** 3 * .7, np.linspace(.5, -.5, n))
def rewind():
    n = int(.7 * SR); tn = ts(n); f = 1800 * np.exp(-tn * 4) + 200
    return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .25 * np.exp(-tn * 2)
def tictac(): return np.concatenate([np.pad(hp(rng.normal(0, 1, int(.02 * SR)), 3000) * .5, (0, int(.23 * SR))) for _ in range(4)])
def torcida(dd=3.0):  # explosão da torcida (gol)
    n = int(dd * SR); tn = ts(n); e = np.minimum(1, tn / .3) * np.exp(-np.maximum(0, tn - .7) / 1.2)
    out = np.zeros((n, 2))
    for c in range(2):
        x = rng.normal(0, 1, n)
        out[:, c] = (bp(x, 300, 3600) + .9 * bp(x, 550, 1150) + .4 * bp(x, 1800, 2700) + .4 * lp(rng.normal(0, 1, n), 180)) * e
    return out / (np.max(np.abs(out)) + 1e-9) * .9
def ooh(dd=1.8):  # "uuuh" da torcida (lance perdido/vexame)
    n = int(dd * SR); tn = ts(n); e = np.minimum(1, tn / .35) * np.minimum(1, (dd - tn) / .7)
    out = np.zeros((n, 2))
    for c in range(2):
        x = rng.normal(0, 1, n); s = tn / dd
        out[:, c] = (bp(x, 420, 820) * (1 - s) + bp(x, 300, 560) * s + .3 * bp(x, 900, 1400)) * e
    return out / (np.max(np.abs(out)) + 1e-9) * .8


FX = dict(apito=apito, apito3=apito3, grave=grave, boom=boom, impacto=impacto, vineboom=vineboom, whoosh=whoosh, ding=ding, pop=pop,
          buzzer=buzzer, tapa=tapa, cartao=cartao, camera=camera, coracao=coracao, trombone=trombone, buzina=buzina, risada=risada,
          riser=riser, subida=subida, reverso=reverso, rewind=rewind, tictac=tictac, torcida=torcida, ooh=ooh)
TERMINA_NO_T = {"subida": 1.3, "reverso": 1.0}  # efeitos que crescem ATÉ o tempo indicado
for e in ev:
    tt, nome, g = e[0], e[1], e[2]
    if nome == "pausa":
        continue
    pan = e[3] if len(e) > 3 else 0.0
    add(sfx, max(0, tt - TERMINA_NO_T.get(nome, 0)), FX[nome](), g, pan)
# whoosh automático: troca de cena (forte) e transição entre clipes (leve), com o pico no instante do corte
for k, r in enumerate(R[1:-1]):
    add(sfx, r - .225, whoosh(.45, 1 if k % 2 == 0 else -1), .5)
for k, c in enumerate(cortes):
    if not c.get("preto") and all(abs(c["t"] - r) > .3 for r in R):
        add(sfx, c["t"] - .18, whoosh(.36, -1 if k % 2 == 0 else 1), .22)
# reverb curto nos efeitos (sala grande, 1,1 s), estéreo
n_ir = int(1.1 * SR); tir = ts(n_ir)
ir = rng.normal(0, 1, (n_ir, 2)) * np.exp(-tir / .28)[:, None]; ir[:int(.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2, 0))
wet = np.stack([fftconvolve(sfx[:, c], ir[:, c])[:N] for c in range(2)], 1)
sfx = sfx + .3 * wet

# ---------------- voz ----------------
for k in range(len(V)):
    sr, w = wavfile.read(d / "voz" / f"f{k + 1}.wav")
    w = w.astype(float) / 32768
    if w.ndim > 1: w = w.mean(1)
    add(voz, V[k][0], w, 1.0)
voz = hp(voz, 80)
e_rms = np.sqrt(np.convolve(voz ** 2, np.ones(441) / 441, "same")) + 1e-9
thr = np.percentile(e_rms[e_rms > 1e-4], 70) if np.any(e_rms > 1e-4) else .1
gc = np.where(e_rms > thr, (thr / e_rms) ** (1 - 1 / 3), 1.0)
voz = voz * np.convolve(gc, np.ones(220) / 220, "same")
voz /= np.max(np.abs(voz)) + 1e-9

# ---------------- mix ----------------
en = np.convolve(np.abs(voz), np.ones(int(.25 * SR)) / int(.25 * SR), "same"); act = np.clip(en / (np.percentile(en, 75) * .5 + 1e-9), 0, 1)
mix = (est(voz) + mus * (.45 * (1 - .72 * act))[:, None] + amb * (.10 * (1 - .5 * act))[:, None]
       + sfx * (.6 * (1 - .3 * act))[:, None])
fl = int(.6 * SR); mix[-fl:] *= np.linspace(1, 0, fl)[:, None]
mix = mix / (np.max(np.abs(mix)) + 1e-9) * .93
wavfile.write(d / "mix_final.wav", SR, (mix * 32767).astype(np.int16)); print("mix ok (estéreo)", round(DUR, 2), "s;", len(cortes), "cortes com whoosh")
