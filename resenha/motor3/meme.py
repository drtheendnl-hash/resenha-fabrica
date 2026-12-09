#!/usr/bin/env python3
"""Motor 'meme de lance' do Resenha FC (estilo dos modelos da pasta MODELOS VIDEOS MEMES do Drive).

Pega UM vídeo do Drive (o lance), corta em segmentos com panorâmica sobre fundo desfocado, põe o placar fixo no topo
(que muda na hora do gol), legenda amarela palavra por palavra em cima de um ÁUDIO escolhido do Drive (mp3 do meme),
efeitos próprios (torcida e pancada no gol) e CTA falado no fim. Saída: final.mp4, previa.jpg, conferencia.jpg, creditos.md.

Nada do Drive fica no repositório: tudo é baixado na máquina temporária do Actions e some no fim do job.
Uso: python meme.py <pasta-do-kit> <pasta-de-saida>      (o kit traz monta.py com CFG["meme"])
Risco aceito pelo Jonatan (30/11/2026): trecho de transmissão e áudio de meme fornecidos por ele.

Modo NARRADO (08/12/2026): sem "audio", o kit traz "falas": [{"t": s, "txt": "..."}]. Cada fala vira voz original (Edge TTS, Antonio),
entra no instante t (o início da voz, sem o silêncio da frente) e gera a legenda palavra por palavra sozinha, no tempo da fala.
"""
import asyncio, json, math, pathlib, re, subprocess, sys, time, wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import drive  # noqa: E402
import kit  # noqa: E402

CANVAS = (1080, 1920)
BANDA_W, BANDA_H = 1080, 1216          # janela de saída; a câmera virtual recorta 960x1080 (zoom 1) da fonte e amplia 1,125x
BANDA_Y = (CANVAS[1] - BANDA_H) // 2
FONTE = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONTE_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
AMARELO, BRANCO = (255, 210, 31), (255, 255, 255)
SR = 44100


def run(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"falhou: {' '.join(a)[:200]}\n{r.stderr[-1500:]}")
    return r


def dur(arq):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)).stdout.strip())


# ------------------------------------------------------------------ cortes da fonte
def cortes_da_fonte(src, ate=70):
    """Instantes (s) em que o vídeo muda de plano. Usado para os segmentos nunca pegarem um pedaço do plano vizinho."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-t", str(ate), "-i", str(src), "-vf", "scale=320:180,select='gt(scene,0.30)',showinfo",
                        "-an", "-f", "null", "-"], capture_output=True, text=True)
    return sorted(float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr))


def ajusta(seg, cortes):
    """Cola o início e o fim do segmento no corte de plano mais próximo (até 0,6 s), com 3 quadros de folga."""
    ini, fim = seg["ini"], seg["ini"] + seg["dur"]
    for c in cortes:
        if abs(c - ini) <= .6:
            ini = c + .06; break
    for c in cortes:
        if abs(c - fim) <= .6 and c > ini + .4:
            fim = c - .06; break
    return ini, fim - ini


def expr_kf(pts):
    """Keyframes [[t, valor], ...] -> expressão linear por partes em t (t local do segmento, em segundos de saída)."""
    pts = sorted(pts)
    e = f"{pts[-1][1]}"
    for i in range(len(pts) - 2, -1, -1):
        (t0, c0), (t1, c1) = pts[i], pts[i + 1]
        e = f"if(lt(t,{t1}),{c0}+({c1}-{c0})*(t-{t0})/({t1}-{t0}),{e})"
    return e


def filtro_camera(seg, rotulo, W0=1920, H0=1080):
    """Câmera virtual sobre a fonte W0xH0: centro (cx, cy em 0..1 da fonte) e zoom z (1 = janela de meia largura da fonte) por keyframes.
    seg['pan'] = [[t, cx], ...]; seg['tilt'] = [[t, cy], ...] (padrão 0.5); seg['zoom'] = [[t, z], ...] (padrão 1)."""
    pan = expr_kf(seg["pan"]); tilt = expr_kf(seg.get("tilt", [[0, 0.5], [1, 0.5]])); z = expr_kf(seg.get("zoom", [[0, 1], [1, 1]]))
    k0 = BANDA_H / H0 if BANDA_H == CANVAS[1] else 2 * BANDA_W / W0   # tela cheia: zoom 1 = janela de altura inteira (608x1080 da fonte)
    k = f"({k0}*({z}))"
    sc = f"scale=w='ceil({W0}*{k}/2)*2':h='ceil({H0}*{k}/2)*2':eval=frame"
    cx = f"clip(({pan})*{W0}*{k}-{BANDA_W // 2},0,{W0}*{k}-{BANDA_W})"
    cy = f"clip(({tilt})*{H0}*{k}-{BANDA_H / 2},0,{H0}*{k}-{BANDA_H})"
    return f"{sc},crop=w={BANDA_W}:h={BANDA_H}:x='{cx}':y='{cy}',setsar=1"


# ------------------------------------------------------------------ imagens (placar, legenda, CTA)
def fonte(tam, negrito=True):
    return ImageFont.truetype(FONTE if negrito else FONTE_B, tam)


def texto_png(texto, tam, cor=AMARELO, contorno=10, larg=980, linha_h=1.05):
    f = fonte(tam)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    linhas, atual = [], ""
    for pal in texto.split():
        t = (atual + " " + pal).strip()
        if d0.textlength(t, font=f) <= larg - 2 * contorno or not atual:
            atual = t
        else:
            linhas.append(atual); atual = pal
    linhas.append(atual)
    h = int(tam * linha_h) * len(linhas) + 2 * contorno + 10
    im = Image.new("RGBA", (larg, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(linhas):
        w = d0.textlength(l, font=f)
        d.text(((larg - w) / 2, contorno + i * int(tam * linha_h)), l, font=f, fill=cor, stroke_width=contorno, stroke_fill=(0, 0, 0))
    return im


def escudo(path, alt=118):
    im = Image.open(path).convert("RGBA"); w = int(im.width * alt / im.height)
    return im.resize((w, alt), Image.LANCZOS)


def placar_png(esq, dir_, texto):
    """Placar 'A x B' desenhado peça por peça (o 'x' fica sempre letra x, sem a ligatura × da fonte)."""
    im = Image.new("RGBA", (CANVAS[0], 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a, _, b = texto.split()
    f = fonte(140); fx = fonte(100)
    wa, wx, wb = d.textlength(a, font=f), d.textlength("x", font=fx), d.textlength(b, font=f)
    gap = 26; tot = wa + wx + wb + 2 * gap; x0 = (CANVAS[0] - tot) / 2
    for t_, x_, ft, dy in ((a, x0, f, 14), ("x", x0 + wa + gap, fx, 38), (b, x0 + wa + wx + 2 * gap, f, 14)):
        d.text((x_, dy), t_, font=ft, fill=BRANCO, stroke_width=9, stroke_fill=(0, 0, 0))
    ce, cd = escudo(esq, 140), escudo(dir_, 140)
    im.alpha_composite(ce, (int(x0 - ce.width - 34), 30))
    im.alpha_composite(cd, (int(x0 + tot + 34), 30))
    return im


def cta_png(l1, l2):
    im = Image.new("RGBA", (980, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 979, 229), 34, fill=(10, 14, 12, 215), outline=AMARELO, width=5)
    for i, (t, tam, cor) in enumerate(((l1, 62, BRANCO), (l2, 54, AMARELO))):
        f = fonte(tam)
        while d.textlength(t, font=f) > 920 and tam > 30:
            tam -= 2; f = fonte(tam)
        w = d.textlength(t, font=f)
        d.text(((980 - w) / 2, 34 + i * 92), t, font=f, fill=cor)
    return im


EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
NOITE, VERMELHO, VERDAO, AZUL, GIZ = (12, 16, 19), (255, 65, 51), (11, 138, 75), (47, 107, 255), (242, 241, 234)


def _texto_c(d, t, cx, cy, tam, cor, borda=0, larg_max=1000):
    f = fonte(tam)
    while d.textlength(t, font=f) > larg_max and tam > 24:
        tam -= 2; f = fonte(tam)
    w = d.textlength(t, font=f)
    d.text((cx - w / 2, cy), t, font=f, fill=cor, stroke_width=borda, stroke_fill=(0, 0, 0))


def cartao_camadas(c):
    """Cena final padrão do canal (igual à cenaCTA do pecas.js): selo, 3 ícones, título, 'é de graça', INSCREVER-SE.
    Devolve [(imagem RGBA 1080x1920, atraso em s)]. A primeira camada é o fundo opaco."""
    W, H = CANVAS
    tipo = c.get("tipo", "seguir"); cam = []
    # fundo: noite + brilho vermelho + listras diagonais leves
    bg = Image.new("RGBA", (W, H), NOITE + (255,)); y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt((x - W / 2) ** 2 + (y - H * .42) ** 2); a = np.clip(1 - r / 1100, 0, 1) ** 1.2 * .42
    arr = np.array(bg).astype(np.float32)
    for k, v in enumerate(VERMELHO): arr[..., k] = arr[..., k] * (1 - a) + v * a
    bg = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(bg, "RGBA")
    for i in range(-H, W + H, 80): d.line([(i, 0), (i - int(H * .6), H)], fill=GIZ + (15,), width=2)
    _texto_c(d, "@resenhafc", W / 2, H - 100, 34, GIZ + (150,), 3)
    cam.append((bg, 0.0))
    # selo
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = fonte(54); t = "AJUDA O RESENHA FC"; w = d.textlength(t, font=f) + 4 * len(t) + 90
    d.rounded_rectangle((W / 2 - w / 2, 170 - 46, W / 2 + w / 2, 170 + 46), 46, fill=VERMELHO)
    x0 = W / 2 - (d.textlength(t, font=f) + 4 * len(t)) / 2
    for ch in t: d.text((x0, 170 - 34), ch, font=f, fill=GIZ); x0 += d.textlength(ch, font=f) + 4
    cam.append((im, .05))
    # ícones
    ef = ImageFont.truetype(EMOJI, 109)
    for i, (k, xc, cor, em, nome) in enumerate((("curtir", 220, AZUL, "👍", "CURTE"), ("seguir", 540, VERMELHO, "🔔", "SEGUE"), ("compartilhar", 860, VERDAO, "📲", "COMPARTILHA"))):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((xc - 105, 560 - 105, xc + 105, 560 + 105), fill=cor)
        e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), em, font=ef, embedded_color=True)
        im.alpha_composite(e, (xc - 68, 560 - 64))
        dest = tipo == "todos" or tipo == k
        _texto_c(d, nome, xc, 560 + 128, 44, AMARELO if dest else GIZ, 8, 300)
        cam.append((im, .12 + i * .1))
    # título
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    _texto_c(d, {"seguir": "SEGUE O CANAL", "curtir": "DEIXA O LIKE", "compartilhar": "MANDA PRO PARÇA", "todos": "CURTE · SEGUE · COMPARTILHA"}[tipo], W / 2, 860, 96, AMARELO, 24, 1000)
    cam.append((im, .5))
    # é de graça
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((W / 2 - 380, 1050 - 52, W / 2 + 380, 1050 + 52), 52, fill=VERDAO)
    _texto_c(d, "É DE GRAÇA · NÃO PRECISA DE CARTÃO", W / 2, 1050 - 24, 38, GIZ, 0, 720)
    cam.append((im, .8))
    # botão
    if tipo in ("seguir", "todos"):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((W / 2 - 230, 1220 - 62, W / 2 + 230, 1220 + 62), 62, fill=(255, 0, 0))
        _texto_c(d, "INSCREVER-SE", W / 2, 1220 - 30, 48, (255, 255, 255), 0, 420)
        cam.append((im, 1.1))
    # pergunta que convida a comentar
    if c.get("l1"):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((50, 1430, 1030, 1660), 34, fill=(10, 14, 12, 215), outline=AMARELO, width=5)
        _texto_c(d, c["l1"], W / 2, 1462, 62, BRANCO, 0, 920); _texto_c(d, c["l2"], W / 2, 1554, 54, AMARELO, 0, 920)
        cam.append((im, c.get("atraso_pergunta", 2.4)))
    return cam


def pop(rng=None):
    n = int(.14 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(900 - 5000 * t) / SR) * np.exp(-t * 30))[:, None] * np.ones((1, 2)) * .5


def ding():
    n = int(.6 * SR); t = np.arange(n) / SR
    return ((np.sin(2 * np.pi * 1320 * t) + .4 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 7))[:, None] * np.ones((1, 2)) * .35


# ------------------------------------------------------------------ áudio
def para_wav(src, dst):
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", str(dst))
    w = wave.open(str(dst)); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32).reshape(-1, 2) / 32768
    return x


def torcida(seg=3.6, rng=np.random.default_rng(11)):
    """Explosão de torcida: ruído de banda larga que sobe rápido e cai devagar."""
    from scipy.signal import butter, sosfilt
    n = int(seg * SR); x = rng.normal(0, 1, (n, 2))
    sos = butter(2, [300 / (SR / 2), 3200 / (SR / 2)], "band", output="sos"); x = sosfilt(sos, x, axis=0)
    t = np.arange(n) / SR
    env = np.minimum(1, t / .35) * np.exp(-np.maximum(0, t - .6) / 1.5)
    mod = 1 + .25 * np.sin(2 * np.pi * 5.5 * t)
    return x * (env * mod)[:, None] / (np.std(x) + 1e-9) * .35


def pancada(rng=np.random.default_rng(5)):
    from scipy.signal import butter, sosfilt
    n = int(1.1 * SR); t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(40 + 80 * np.exp(-t * 9)) / SR) * np.exp(-t * 3.4)
    estalo = sosfilt(butter(2, 2500 / (SR / 2), "high", output="sos"), rng.normal(0, 1, n)) * np.exp(-t * 70) * .5
    return np.tanh((sub + estalo) * 1.7)[:, None] * np.ones((1, 2)) * .8


def tts(fala, dst, rate="+8%"):
    import edge_tts
    async def go():
        for k in range(5):
            try:
                await edge_tts.Communicate(fala, "pt-BR-AntonioNeural", rate=rate).save(str(dst)); return
            except Exception as e:  # noqa: BLE001
                print("  Edge falhou", type(e).__name__, "tentando de novo")
                await asyncio.sleep(4 * (k + 1))
        sys.exit("Edge TTS não respondeu")
    asyncio.run(go())



def voz_ativa(x, lim=.02):
    """(início, fim) em amostras da parte com voz (tira o silêncio das pontas do TTS)."""
    ativo = np.where(np.abs(x).max(axis=1) > lim)[0]
    return (int(ativo[0]), int(ativo[-1])) if len(ativo) else (0, len(x))


def grupos_de_palavras(txt, max_pal=2, max_car=14):
    """Quebra a fala em pedaços de 1 a 2 palavras (a legenda palavra por palavra do estilo meme)."""
    pals = [w for w in re.sub(r"\.{2,}|…", ",", txt).replace(" ,", ",").split() if w]
    out, atual = [], []
    for w in pals:
        if atual and (len(atual) >= max_pal or len(" ".join(atual + [w])) > max_car):
            out.append(" ".join(atual)); atual = []
        atual.append(w)
        if re.search(r"[.!?,]$", w):
            out.append(" ".join(atual)); atual = []
    if atual:
        out.append(" ".join(atual))
    return out


def gera_falas(cfg, p):
    """Voz de cada fala + legendas automáticas. Devolve [(wav, t_da_voz, amostras_ini)] e acrescenta em cfg['legendas']."""
    vozes = []
    for i, fl in enumerate(cfg.get("falas", [])):
        mp3 = p / f"_f{i}.mp3"
        tts(fl["txt"], mp3, fl.get("rate", cfg.get("rate_voz", "+12%")))
        x = para_wav(mp3, p / f"_f{i}.wav"); a, b = voz_ativa(x)
        d = (b - a) / SR; vozes.append((x, fl["t"], a, fl.get("g", 1.2)))
        gs = grupos_de_palavras(fl["txt"]); pesos = [len(g) + 2 for g in gs]; t0 = fl["t"]
        print(f"  fala {i}: t={t0:.2f} dur={d:.2f} fim={t0 + d:.2f}  {fl['txt']}")
        for g, pe in zip(gs, pesos):
            dg = d * pe / sum(pesos); txt = g.upper().rstrip(".,")
            tam = 132 if len(txt) <= 8 else 112 if len(txt) <= 14 else 96
            if txt.endswith("!"):
                tam = int(tam * 1.12)
            cfg["legendas"].append([round(t0, 3), round(t0 + dg, 3), txt, tam, fl.get("y", 1180)]); t0 += dg
    return vozes


def ambiente(seg, rng=np.random.default_rng(3)):
    """Cama de estádio bem baixinha (ruído de banda média) para os espaços entre as falas não ficarem mortos."""
    from scipy.signal import butter, sosfilt
    n = int(seg * SR); x = rng.normal(0, 1, (n, 2))
    x = sosfilt(butter(2, [200 / (SR / 2), 2200 / (SR / 2)], "band", output="sos"), x, axis=0)
    t = np.arange(n) / SR
    return x * (1 + .2 * np.sin(2 * np.pi * .35 * t))[:, None] / (np.std(x) + 1e-9) * .5


def recorta_trilha(x, de, ate, folga=.12):
    """Corta [de, ate] da trilha prendendo as pontas no ponto mais quieto perto (±folga s): nunca corta no meio de uma palavra."""
    n = int(.01 * SR); env = np.sqrt(np.convolve(np.mean(x ** 2, axis=1), np.ones(n) / n, "same"))
    def quieto(t):
        a, b = max(0, int((t - folga) * SR)), min(len(x) - 1, int((t + folga) * SR))
        return a + int(np.argmin(env[a:b])) if b > a else int(t * SR)
    i, j = quieto(de), quieto(ate)
    if j - i < int(.2 * SR):   # trilha mais curta que o pedido (ou pontas coladas): usa o trecho como foi pedido e avisa
        print(f"  AVISO: trecho {de:.2f}-{ate:.2f} da trilha de {len(x) / SR:.2f} s ficou vazio; usando o recorte direto")
        i, j = min(int(de * SR), max(0, len(x) - int(.3 * SR))), min(int(ate * SR), len(x))
    y = x[i:j].copy(); f = max(1, min(int(.012 * SR), len(y) // 4))
    y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]
    return y, i / SR


def mapa_trilha(clipes, t_src, arq=None):
    """Instante da trilha original -> instante no vídeo (pelo trecho que o contém). Com várias trilhas, 'arq' escolhe a trilha."""
    for c in clipes:
        if arq is not None and c.get("arq") != arq:
            continue
        if c["de"] - .05 <= t_src <= c["ate"] + .05:
            return c["t"] + (t_src - c.get("de_real", c["de"]))
    return None


_TRILHAS = {}
RMS_VOZES = []


def trilha_wav(c, baixados, p):
    """wav da trilha de um clipe: 'arq' do clipe (mistura de várias trilhas) ou a trilha principal do audio."""
    chave = "audio:" + c["arq"] if c.get("arq") else "audio"
    if chave not in _TRILHAS:
        _TRILHAS[chave] = para_wav(baixados[chave], p / f"_a{len(_TRILHAS)}.wav")
        print(f"  trilha '{chave}': {len(_TRILHAS[chave]) / SR:.2f} s")
    return _TRILHAS[chave]


def misturar(cfg, total, p, baixados, vozes=()):
    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    if cfg.get("audio", {}).get("clipes"):   # EDIÇÃO: cada fala da trilha vai para o ponto certo do vídeo
        a = cfg["audio"]
        if a.get("ambiente"):
            amb = ambiente(len(mix) / SR + 1)[: len(mix)] * a["ambiente"]
            f_amb = int(cfg["cta"].get("t", total) * SR); amb[f_amb:] *= 0   # sem cama de ambiente no cartão final (a fala do CTA aparece limpa)
            amb[max(0, f_amb - int(.3 * SR)):f_amb] *= np.linspace(1, 0, min(f_amb, int(.3 * SR)))[:, None]
            mix += amb
        for c in a["clipes"]:
            x = trilha_wav(c, baixados, p)
            y, ini_real = recorta_trilha(x, c["de"], c["ate"])
            i = int(c["t"] * SR); y = y * c.get("g", a.get("ganho", 1.0))
            act = y[np.abs(y).max(axis=1) > .02]
            if len(act):
                RMS_VOZES.append(float(np.sqrt(np.mean(act ** 2))))
            mix[i:i + len(y)] += y[: len(mix) - i]
            print(f"  trilha {c['de']:.2f}-{c['ate']:.2f} (cortada em {ini_real:.2f}) -> vídeo {c['t']:.2f}-{c['t'] + len(y) / SR:.2f}")
    elif cfg.get("audio"):
        a = cfg["audio"]
        voz = para_wav(baixados["audio"], p / "_a.wav")[: int(a.get("ate", 15.4) * SR)]
        f = int(a.get("fade", .3) * SR); voz[-f:] *= np.linspace(1, 0, f)[:, None]
        mix[: len(voz)] += voz * a.get("ganho", 1.0)
    for x, t, a0, g in vozes:   # falas narradas: o começo da voz cai exatamente em t
        i = int(t * SR) - a0; y = x
        if i < 0:
            y = x[-i:]; i = 0
        mix[i:i + len(y)] += y[: len(mix) - i] * g
    for e in cfg.get("sfx", []):
        x = {"torcida": torcida, "pancada": pancada}[e["tipo"]]()
        i = int(e["t"] * SR); mix[i:i + len(x)] += x[: len(mix) - i] * e.get("g", 1.0)
    c = cfg["cta"]
    if not (p / "_cta.mp3").exists():
        tts(c["fala"], p / "_cta.mp3")
    x = para_wav(p / "_cta.mp3", p / "_cta.wav"); i = int((c["t"] + (.1 if c.get("cartao") else 0)) * SR)
    ativo = x[np.abs(x).max(axis=1) > .02]
    g_cta = c.get("g", 1.15)
    if "g_rel" in c and len(ativo) and RMS_VOZES:   # a voz do CTA fica tão forte quanto as falas do vídeo (a TTS sai bem mais baixa)
        alvo = float(np.median(RMS_VOZES)); g_cta = min(5.0, alvo / (float(np.sqrt(np.mean(ativo ** 2))) + 1e-9) * c["g_rel"])
        print(f"  CTA: voz {float(np.sqrt(np.mean(ativo ** 2))):.3f} rms, alvo {alvo:.3f} -> ganho {g_cta:.2f}")
    mix[i:i + len(x)] += x[: len(mix) - i] * g_cta

    if c.get("cartao"):
        for dt, fn, g, pan in ((.06, pop, 1, 0), (.3, pop, 1, -.3), (.5, pop, 1, .3), (.7, ding, 1, 0)):
            y = fn() * g; j = int((c["t"] + dt) * SR); L, R = 1 - max(0, pan), 1 + min(0, pan)
            y = y * np.array([L, R], np.float32); mix[j:j + len(y)] += y[: len(mix) - j]
    mix = np.tanh(mix * .9)
    wav = p / "mix.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    return wav


# ------------------------------------------------------------------ montagem
def montar(cfg, kit_dir, p):
    global BANDA_W, BANDA_H, BANDA_Y
    if cfg.get("tela") == "cheia":   # padrão dos memes-modelo: o lance ocupa a tela toda (sem faixas pretas), placar no topo
        BANDA_W, BANDA_H, BANDA_Y = CANVAS[0], CANVAS[1], 0
    p.mkdir(parents=True, exist_ok=True)
    cred = [f"# Créditos do {cfg['id']}", ""]
    baixados = {}
    pedidos = [("video", cfg["video"])] + ([("audio", cfg["audio"]["arq"])] if cfg.get("audio", {}).get("arq") else [])
    for c in cfg.get("audio", {}).get("clipes", []):   # mistura: cada clipe pode pedir outra trilha
        if c.get("arq") and ("audio:" + c["arq"], c["arq"]) not in pedidos:
            pedidos.append(("audio:" + c["arq"], c["arq"]))
    for chave, nome in pedidos:
        d = drive.baixa(nome, p / f"_{len(baixados)}_{chave.split(':')[0]}.bin")
        if not d:
            sys.exit(f"'{nome}' não está na pasta do Drive")
        baixados[chave] = d
    src = baixados["video"]
    W0, H0 = (int(v) for v in run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src)).stdout.strip().split(","))
    print("fonte:", W0, "x", H0)
    cortes = cortes_da_fonte(src, cfg.get("cortes_ate", 70)); print("cortes de plano da fonte:", [round(c, 2) for c in cortes])

    # escudos
    esc = {}
    for lado, cod in (("esq", cfg["placar"]["esq"]), ("dir", cfg["placar"]["dir"])):
        loc = kit.W / "resenha" / "escudos" / f"{cod}_w.png"
        if not loc.exists():
            titulo = cfg["placar"]["wiki"][cod]
            loc = p / f"{cod}.png"
            for lang in ("pt", "en", "es"):
                try:
                    d = kit.get_json(f"https://{lang}.wikipedia.org/w/api.php?" + __import__("urllib.parse").parse.urlencode(
                        {"action": "query", "format": "json", "titles": titulo, "prop": "pageimages", "piprop": "thumbnail", "pithumbsize": 600, "redirects": 1}))
                    th = next((pg.get("thumbnail", {}).get("source") for pg in (d.get("query") or {}).get("pages", {}).values() if pg.get("thumbnail")), None)
                    if th and kit.baixar(th, p / f"{cod}_raw"):
                        Image.open(p / f"{cod}_raw").convert("RGBA").save(loc); cred.append(f"- Escudo {titulo}: Wikipédia ({lang}), uso editorial/informativo."); break
                except Exception as e:  # noqa: BLE001
                    print("  escudo falhou", cod, lang, str(e)[:80])
                time.sleep(2)
            if not loc.exists():  # sem escudo: círculo com a sigla (nunca deixa o render quebrar)
                im = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
                dd.ellipse((8, 8, 292, 292), fill=(200, 30, 40, 255), outline=(255, 255, 255, 255), width=10)
                f = fonte(110); w = dd.textlength(cod.upper(), font=f); dd.text(((300 - w) / 2, 85), cod.upper(), font=f, fill=BRANCO)
                im.save(loc); print("  AVISO: escudo", cod, "não encontrado; usando sigla")
        esc[lado] = loc
    cred.append("- Escudos do Palmeiras: uso editorial/informativo (ver resenha/escudos/creditos.json).")

    # vozes narradas (gera as legendas antes de desenhar)
    cfg.setdefault("legendas", [])
    if cfg.get("audio", {}).get("clipes"):   # início real de cada trecho (preso ao ponto mais quieto) para a legenda cair na palavra
        for c in cfg["audio"]["clipes"]:
            c["de_real"] = recorta_trilha(trilha_wav(c, baixados, p), c["de"], c["ate"])[1]
    vozes = gera_falas(cfg, p)
    cfg["cta"].setdefault("t", round(sum(sg["saida"] for sg in cfg["segmentos"]), 3))

    # imagens de sobreposição
    ims = []   # (arquivo, x, y, ini, fim)
    for k, (t, txt) in enumerate(cfg["placar"]["estados"]):
        fim = cfg["placar"]["estados"][k + 1][0] if k + 1 < len(cfg["placar"]["estados"]) else 999
        f = p / f"placar{k}.png"; placar_png(esc["esq"], esc["dir"], txt).save(f); ims.append((f, 0, 80, t, fim))
    for k, (ini, fim, txt, tam, y) in enumerate(cfg["legendas"]):
        f = p / f"leg{k}.png"; im = texto_png(txt, tam); im.save(f); ims.append((f, 50, int(y - im.height / 2), ini, fim))
    for nl, (ini, fim, txt, tam, y, *rest) in enumerate(cfg.get("legendas_trilha", [])):   # legendas marcadas no tempo da trilha original (6º item: trilha)
        arq_l = rest[0] if rest else None
        a0, b0 = mapa_trilha(cfg["audio"]["clipes"], ini, arq_l), mapa_trilha(cfg["audio"]["clipes"], fim - .01, arq_l)
        if a0 is None or b0 is None:
            sys.exit(f"legenda '{txt}' fora dos trechos da trilha")
        f = p / f"legt{nl}.png"; im = texto_png(txt, tam); im.save(f)
        ims.append((f, 50, int(y - im.height / 2), round(a0, 3), round(b0 + .01, 3)))
    c = cfg["cta"]; cdur = 0.0
    f = p / "marca.png"; texto_png(cfg["marca"], 34, (255, 255, 255, 150), 3, 700).save(f); ims.append((f, 190, cfg.get("marca_y", 1860), 0, 999))
    for ne, (ini, fim, em, cx, cy, tam) in enumerate(cfg.get("emojis", [])):   # piada visual no instante da palavra (como a foto do careca nos modelos)
        e = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), em, font=ImageFont.truetype(EMOJI, 109), embedded_color=True)
        e = e.resize((tam, int(tam * 128 / 136)), Image.LANCZOS); f = p / f"emo{ne}.png"; e.save(f)
        ims.append((f, int(cx - e.width / 2), int(cy - e.height / 2), ini, fim))
    if c.get("cartao"):   # cena final padrão do canal; a duração acompanha a fala
        tts(c["fala"], p / "_cta.mp3", c.get("rate", "+8%")); cdur = max(dur(p / "_cta.mp3") + .4, c.get("dur_min", 4.0))
        for k, (im, atraso) in enumerate(cartao_camadas(c)):
            f = p / f"cartao{k}.png"; im.save(f); ims.append((f, 0, 0, c["t"] + atraso, 999))
    else:
        f = p / "cta.png"; cta_png(c["l1"], c["l2"]).save(f); ims.append((f, 50, 1612, c["t"], 999))

    # segmentos da fonte
    partes, total = [], 0.0
    fg = []
    for i, s in enumerate(cfg["segmentos"]):
        cam = filtro_camera(s, f"s{i}", W0, H0)
        if "congela" in s:   # quadro parado: pega UM quadro da fonte no instante 'congela' e segura por 'saida' s
            ts_ = s["congela"]; n = int(round(s["saida"] * 30))
            print(f"segmento {i}: congela fonte {ts_:.2f} por {s['saida']:.2f} s")
            fg.append(f"[0:v]trim=start={ts_:.3f}:end={ts_ + .05:.3f},setpts=PTS-STARTPTS,fps=30,trim=end_frame=1,"
                      f"loop=loop={n}:size=1:start=0,setpts=N/30/TB,{cam}[s{i}]")
        else:
            ini, d = ajusta(s, cortes)
            print(f"segmento {i}: fonte {s['ini']:.2f}+{s['dur']:.2f} -> {ini:.2f}+{d:.2f} (saída {s['saida']:.2f} s)")
            fator = s["saida"] / d
            fg.append(f"[0:v]trim=start={ini:.3f}:duration={d:.3f},setpts=(PTS-STARTPTS)*{fator:.5f},fps=30,{cam}[s{i}]")
        partes.append(f"[s{i}]"); total += s["saida"]
    if cdur:   # trecho do cartão: o fundo do cartão cobre tudo; aqui só garante vídeo até o fim
        fg.append(f"color=c=0x0C1013:s={BANDA_W}x{BANDA_H}:r=30:d={cdur:.3f},format=yuv420p,setsar=1[cartao]")
        partes.append("[cartao]"); total += cdur
    fg.append("".join(partes) + f"concat=n={len(partes)}:v=1:a=0[corpo]")
    fg.append("[corpo]split[c1][c2]")
    fg.append(f"[c2]scale={CANVAS[0]}:{CANVAS[1]}:force_original_aspect_ratio=increase,crop={CANVAS[0]}:{CANVAS[1]},gblur=sigma=38,eq=brightness=-0.22[fundo]")
    fg.append(f"[fundo][c1]overlay=0:{BANDA_Y}[b0]")
    ult = "b0"
    for k, (f, x, y, ini, fim) in enumerate(ims):
        fg.append(f"[{ult}][{k + 1}:v]overlay={x}:{y}:enable='between(t,{ini},{fim})'[b{k + 1}]"); ult = f"b{k + 1}"
    fg.append(f"[{ult}]format=yuv420p[saida]")
    script = p / "graph.txt"; script.write_text(";\n".join(fg), encoding="utf-8")

    wav = misturar(cfg, total, p, baixados, vozes)
    entradas = ["-i", str(src)]
    for f, *_ in ims:
        entradas += ["-i", str(f)]
    entradas += ["-i", str(wav)]
    na = len(ims) + 1
    mudo = p / "video_mudo.mp4"
    run("ffmpeg", "-loglevel", "error", "-y", *entradas, "-filter_complex_script", str(script), "-map", "[saida]", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-an", str(mudo))
    run("ffmpeg", "-loglevel", "error", "-y", "-i", str(mudo), "-i", str(wav), "-t", f"{total:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-af", "loudnorm=I=-11:TP=-1.5:LRA=9", "-movflags", "+faststart", str(p / "final.mp4"))
    print("final.mp4:", round(dur(p / "final.mp4"), 2), "s")

    # prévia e conferência
    fin = p / "final.mp4"
    def quadro(t, f):
        run("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(fin), "-frames:v", "1", str(f))
    pts = cfg.get("previa", [1.0, 6.0, 11.0, 11.9, 12.4, 13.5, 15.0, 17.5])
    S = Image.new("RGB", (270 * 4, 480 * math.ceil(len(pts) / 4)))
    for i, t in enumerate(pts):
        f = p / f"_p{i}.jpg"; quadro(t, f); S.paste(Image.open(f).resize((270, 480)), ((i % 4) * 270, (i // 4) * 480))
    S.save(p / "previa.jpg", quality=88)
    n = int(total); S = Image.new("RGB", (216 * 5, 384 * math.ceil((n + 1) / 5)))
    for i in range(n + 1):
        f = p / f"_c{i}.jpg"; quadro(min(i + .1, total - .1), f); S.paste(Image.open(f).resize((216, 384)), ((i % 5) * 216, (i // 5) * 384))
    S.save(p / "conferencia.jpg", quality=84)
    cred += [f"- Lance: trecho de transmissão fornecido pelo canal ({cfg.get('fonte_credito', 'CONMEBOL Libertadores, final 2026')}); uso por conta e risco do Resenha FC.",
             ("- Áudio: trilha de meme fornecida pelo canal; uso por conta e risco do Resenha FC." if cfg.get("audio") else "- Narração: voz sintética (IA), texto original do canal."),
             "- Voz do CTA, efeitos e gráficos: IA/código."]
    (p / "creditos.md").write_text("\n".join(cred) + "\n", encoding="utf-8")
    for f in p.glob("_*"):
        f.unlink()
    for f in ("mix.wav", "video_mudo.mp4"):
        (p / f).unlink(missing_ok=True)
    return total


if __name__ == "__main__":
    kit_dir = pathlib.Path(sys.argv[1]); saida = pathlib.Path(sys.argv[2])
    import importlib.util
    spec = importlib.util.spec_from_file_location("monta_kit", kit_dir / "monta.py")
    # só lê o CFG do kit (monta.py não roda nada fora do __main__)
    m = importlib.util.module_from_spec(spec); sys.argv = ["monta.py"]; spec.loader.exec_module(m)
    montar(m.CFG["meme"], kit_dir, saida)
