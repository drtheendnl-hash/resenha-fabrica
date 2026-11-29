#!/usr/bin/env python3
"""Grava a narração de um roteiro e salva o tempo de cada palavra.

Motor de voz (em ordem de preferência):
  1. Gemini TTS (voz "Cruz", a mesma do Short da Nvidia de 17/11): precisa do secret GEMINI_API_KEY.
  2. Edge TTS (gratuita): usada quando não há chave ou quando o Gemini falha. O vídeo nunca fica sem voz.

python motor/narrar.py roteiros/001-whatsapp-iphone.json
python motor/narrar.py roteiros/001-whatsapp-iphone.json --motor edge          # força a voz gratuita
python motor/narrar.py roteiros/001-whatsapp-iphone.json --voz Cruz            # outra voz do Gemini
python motor/narrar.py --testar                                                # 1 frase de teste (confere chave, voz e tempo)

Gera em saida/<id>/:
  narracao.m4a    a fala completa, já com as pausas entre cenas
  timeline.json   duração real de cada cena e tempo de cada palavra (o render.mjs usa isso)

Variáveis opcionais: GEMINI_TTS_MODELO, GEMINI_TTS_VOZ, GEMINI_TTS_ESTILO, NARRACAO_MOTOR (auto|gemini|edge).
Depois rode: node motor/render.mjs roteiros/<arquivo>.json
"""
import argparse
import asyncio
import base64
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PAUSA = 0.28  # respiro no fim de cada cena, em segundos

# ---- Gemini TTS -------------------------------------------------------------
GEMINI_MODELO = os.environ.get("GEMINI_TTS_MODELO", "gemini-3.8-flash-tts")
GEMINI_VOZ = os.environ.get("GEMINI_TTS_VOZ", "Cruz")  # aprovada pelo Jonatan em 17/11 (Short da Nvidia)
# Estilo = instrução curta e em inglês no começo do texto ("Say ...: fala"). O formato antigo "DIRECTOR'S NOTES" com texto longo
# em português foi LIDO EM VOZ ALTA pelo Gemini no Short do Resenha FC (21/11/2026); por isso não é mais usado.
GEMINI_ESTILO = os.environ.get(
    "GEMINI_TTS_ESTILO",
    "Say in a firm, fast-paced, confident tone, stressing the numbers",
)
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent"

# ---- Edge TTS (reserva) -----------------------------------------------------
# Tech em 30s: Emma (aprovada em 09/11). Resenha FC: Antonio — o workflow define NARRACAO_VOZ_EDGE / NARRACAO_RITMO_EDGE.
VOZ_EDGE = os.environ.get("NARRACAO_VOZ_EDGE") or "en-US-EmmaMultilingualNeural"
RITMO_EDGE = os.environ.get("NARRACAO_RITMO_EDGE") or "+20%"  # Shorts pedem fala um pouco mais rápida


def duracao(arquivo: pathlib.Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arquivo)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def limpar(texto: str) -> str:
    return texto.replace("*", "").strip()


# =============================================================================
# Tempo de cada palavra sem modelo de reconhecimento: usa as pausas reais da fala.
# A fala do Gemini respira nas vírgulas e pontos; cada trecho entre duas pausas
# recebe as palavras do trecho correspondente do roteiro, divididas pelo tamanho.
# =============================================================================
PONTUACAO = re.compile(r"[,.;:!?…]+[\"')\]]*$")


def silencios(wav: pathlib.Path, ruido="-32dB", minimo=0.12) -> list[tuple[float, float]]:
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav), "-af", f"silencedetect=noise={ruido}:d={minimo}", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", out)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    total = duracao(wav)
    pares = []
    for i, s in enumerate(ini):
        pares.append((max(s, 0.0), fim[i] if i < len(fim) else total))
    return pares


def alinhar(texto: str, wav: pathlib.Path) -> list[dict]:
    """Devolve [{"w","s","e"}] com o tempo de cada palavra, relativo ao início do áudio."""
    tokens = limpar(texto).split()
    if not tokens:
        return []
    total = duracao(wav)
    sil = silencios(wav)
    # começo e fim da voz: descontados os silêncios das pontas
    v_ini, v_fim = 0.0, total
    if sil and sil[0][0] <= 0.05:
        v_ini = sil[0][1]
    if sil and sil[-1][1] >= total - 0.05:
        v_fim = sil[-1][0]
    if v_fim - v_ini < 0.3:  # áudio quase vazio: distribui no total
        v_ini, v_fim = 0.0, total
    internas = [(a, b) for a, b in sil if a > v_ini + 0.08 and b < v_fim - 0.08]

    # frases do roteiro (fecham em pontuação)
    frases, atual = [], []
    for t in tokens:
        atual.append(t)
        if PONTUACAO.search(t):
            frases.append(atual)
            atual = []
    if atual:
        frases.append(atual)

    peso = lambda palavra: len(re.sub(r"\W", "", palavra)) + 1  # sílaba aproximada pelo tamanho
    pesos_frase = [sum(peso(t) for t in f) for f in frases]
    soma = sum(pesos_frase)

    # fronteiras entre frases: a pausa real mais perto do ponto esperado (ou o ponto esperado, se não houver)
    fronteiras = []  # (fim_da_frase, inicio_da_proxima)
    usado_ate = -1
    acumulado = 0
    span = v_fim - v_ini
    for k in range(len(frases) - 1):
        acumulado += pesos_frase[k]
        esperado = v_ini + span * acumulado / soma
        melhor, dist = None, None
        for j in range(usado_ate + 1, len(internas)):
            meio = (internas[j][0] + internas[j][1]) / 2
            d = abs(meio - esperado)
            if dist is None or d < dist:
                melhor, dist = j, d
        if melhor is not None and dist <= 0.14 * span:
            fronteiras.append(internas[melhor])
            usado_ate = melhor
        else:
            fronteiras.append((esperado, esperado))
    limites = [(v_ini, None)]
    for a, b in fronteiras:
        limites[-1] = (limites[-1][0], a)
        limites.append((b, None))
    limites[-1] = (limites[-1][0], v_fim)

    palavras = []
    for frase, (a, b) in zip(frases, limites):
        b = max(b, a + 0.05)
        pw = [peso(t) for t in frase]
        t0 = a
        for t, p in zip(frase, pw):
            dur = (b - a) * p / sum(pw)
            palavras.append({"w": t, "s": round(t0, 3), "e": round(t0 + dur, 3)})
            t0 += dur
    return palavras


# =============================================================================
# Gemini TTS
# =============================================================================
def pedir_gemini(texto: str, voz: str, chave: str) -> bytes:
    """Uma chamada ao Gemini TTS; devolve PCM 16 bits mono (taxa no segundo item)."""
    prompt = f"{GEMINI_ESTILO}: {limpar(texto)}" if GEMINI_ESTILO else limpar(texto)
    corpo = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}},
        },
    }
    req = urllib.request.Request(
        GEMINI_URL.format(modelo=GEMINI_MODELO),
        data=json.dumps(corpo).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": chave},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        dados = json.loads(r.read().decode("utf-8"))
    for cand in dados.get("candidates", []):
        for parte in cand.get("content", {}).get("parts", []):
            inline = parte.get("inlineData") or parte.get("inline_data")
            if inline and inline.get("data"):
                mime = inline.get("mimeType") or inline.get("mime_type") or ""
                m = re.search(r"rate=(\d+)", mime)
                return base64.b64decode(inline["data"]), int(m.group(1)) if m else 24000
    raise RuntimeError("Gemini não devolveu áudio: " + json.dumps(dados)[:300])


def gemini_cena(texto: str, voz: str, chave: str, destino: pathlib.Path) -> None:
    """Gera a fala da cena em WAV (48 kHz), com retentativas para limite de uso e falha passageira."""
    chave_cache = hashlib.sha1(f"v2|{GEMINI_MODELO}|{voz}|{GEMINI_ESTILO}|{limpar(texto)}".encode()).hexdigest()[:12]
    cache = destino.with_suffix(f".{chave_cache}.wav")
    if cache.exists():
        destino.write_bytes(cache.read_bytes())
        return
    espera = [5, 15, 30, 60]
    for tentativa in range(len(espera) + 1):
        try:
            pcm, taxa = pedir_gemini(texto, voz, chave)
            break
        except urllib.error.HTTPError as e:
            corpo = e.read().decode("utf-8", "ignore")[:300]
            if e.code in (429, 500, 502, 503, 504) and tentativa < len(espera):
                print(f"  Gemini {e.code}; nova tentativa em {espera[tentativa]} s")
                time.sleep(espera[tentativa])
                continue
            raise RuntimeError(f"Gemini HTTP {e.code}: {corpo}")
        except (urllib.error.URLError, TimeoutError, RuntimeError) as e:
            if tentativa < len(espera):
                print(f"  Gemini falhou ({e}); nova tentativa em {espera[tentativa]} s")
                time.sleep(espera[tentativa])
                continue
            raise
    # PCM bruto -> WAV 48 kHz, cortando o silêncio do começo e do fim (a cena recebe a pausa depois)
    bruto = destino.with_suffix(".pcm")
    bruto.write_bytes(pcm)
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(taxa), "-ac", "1", "-i", str(bruto),
         "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
                "aresample=48000", "-ac", "1", str(destino)],
        check=True,
    )
    bruto.unlink(missing_ok=True)
    # Guarda: se o Gemini leu instruções em voz alta (ou falou só um pedaço), a duração por palavra foge do normal.
    palavras = max(1, len(limpar(texto).split()))
    por_palavra = duracao(destino) / palavras
    if palavras >= 4 and not (0.18 <= por_palavra <= 0.75):
        destino.unlink(missing_ok=True)
        raise RuntimeError(f"fala com duração suspeita ({por_palavra:.2f} s/palavra): possível leitura das instruções ou corte")
    cache.write_bytes(destino.read_bytes())


def narrar_gemini(roteiro: dict, pasta: pathlib.Path, voz: str, chave: str):
    cenas, partes = [], []
    for i, cena in enumerate(roteiro["cenas"], 1):
        wav = pasta / f"voz-{i:02d}.wav"
        gemini_cena(cena["fala"], voz, chave, wav)
        palavras = alinhar(cena["fala"], wav)
        dur = duracao(wav) + PAUSA
        cenas.append({"dur": round(dur, 3), "palavras": palavras})
        partes.append((wav, dur))
        print(f"cena {i}: {dur:.2f} s, {len(palavras)} palavras (Gemini {voz})")
    return cenas, partes


# =============================================================================
# Edge TTS (reserva)
# =============================================================================
async def falar_edge(texto: str, voz: str, destino: pathlib.Path) -> list[dict]:
    import edge_tts  # só aqui: com o Gemini funcionando, nem precisa estar instalado
    texto = limpar(texto)
    try:
        com = edge_tts.Communicate(texto, voz, rate=RITMO_EDGE, boundary="WordBoundary")
    except TypeError:  # versões antigas do edge-tts já mandam WordBoundary por padrão
        com = edge_tts.Communicate(texto, voz, rate=RITMO_EDGE)
    palavras = []
    with open(destino, "wb") as f:
        async for parte in com.stream():
            if parte["type"] == "audio":
                f.write(parte["data"])
            elif parte["type"] == "WordBoundary":
                ini = parte["offset"] / 1e7
                palavras.append({"w": parte["text"], "s": round(ini, 3), "e": round(ini + parte["duration"] / 1e7, 3)})
    return palavras


async def narrar_edge(roteiro: dict, pasta: pathlib.Path, voz: str):
    cenas, partes = [], []
    for i, cena in enumerate(roteiro["cenas"], 1):
        mp3 = pasta / f"cena-{i:02d}.mp3"
        palavras = await falar_edge(cena["fala"], voz, mp3)
        dur = duracao(mp3) + PAUSA
        cenas.append({"dur": round(dur, 3), "palavras": palavras})
        partes.append((mp3, dur))
        print(f"cena {i}: {dur:.2f} s, {len(palavras)} palavras (Edge {voz})")
    return cenas, partes


# =============================================================================
def juntar(partes, pasta: pathlib.Path, destino: pathlib.Path) -> None:
    """Cada cena vira um trecho com a duração exata da cena; depois junta tudo e nivela o volume."""
    trechos = []
    for i, (arq, dur) in enumerate(partes, 1):
        wav = pasta / f"cena-{i:02d}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(arq), "-af", "apad",
                        "-t", f"{dur:.3f}", "-ar", "48000", "-ac", "2", str(wav)], check=True)
        trechos.append(wav)
    lista = pasta / "lista.txt"
    lista.write_text("".join(f"file '{p}'\n" for p in trechos), encoding="utf-8")
    tmp = destino / "narracao.tmp.m4a"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", str(tmp)], check=True)
    tmp.rename(destino / "narracao.m4a")


def testar() -> None:
    chave = os.environ.get("GEMINI_API_KEY", "")
    if not chave:
        sys.exit("Sem GEMINI_API_KEY: crie a chave em aistudio.google.com e guarde como secret do repositório.")
    pasta = RAIZ / "saida" / "_teste"
    pasta.mkdir(parents=True, exist_ok=True)
    frase = "A Nvidia ficou sem CEO e vendeu mais que o dobro. No balanço de 17 de novembro, a empresa faturou 115,8 bilhões de dólares."
    wav = pasta / "teste.wav"
    gemini_cena(frase, GEMINI_VOZ, chave, wav)
    pal = alinhar(frase, wav)
    print(f"OK: voz {GEMINI_VOZ}, modelo {GEMINI_MODELO}, {duracao(wav):.2f} s, {len(pal)} palavras")
    print(" ".join(f"{p['w']}@{p['s']:.2f}" for p in pal[:8]), "...")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("roteiro", nargs="?")
    ap.add_argument("--voz", default=None, help="voz do Gemini (ex.: Cruz) ou, com --motor edge, voz Edge (ex.: pt-BR-FranciscaNeural)")
    ap.add_argument("--motor", choices=["auto", "gemini", "edge"], default=os.environ.get("NARRACAO_MOTOR", "auto"))
    ap.add_argument("--testar", action="store_true")
    a = ap.parse_args()
    if a.testar:
        return testar()
    if not a.roteiro:
        ap.error("informe o roteiro")

    roteiro = json.loads(pathlib.Path(a.roteiro).read_text(encoding="utf-8"))
    destino = RAIZ / "saida" / roteiro["id"]
    pasta = destino / "audio"
    pasta.mkdir(parents=True, exist_ok=True)

    chave = os.environ.get("GEMINI_API_KEY", "")
    # Um roteiro pode fixar o idioma e a voz para não depender do TTS padrão.
    # Fundamental para notícias pt-BR: o Gemini já leu instruções em inglês.
    config_voz = roteiro.get("narracao") or {}
    if a.motor == "auto" and config_voz.get("motor") in ("edge", "gemini"):
        a.motor = config_voz["motor"]
    voz_pedida = a.voz or config_voz.get("voz") or ""
    if voz_pedida.endswith("Neural"):  # nome de voz do Edge: respeita o pedido
        a.motor = "edge"
    usar_gemini = a.motor == "gemini" or (a.motor == "auto" and chave)
    if usar_gemini and not chave:
        sys.exit("Motor gemini pedido, mas falta GEMINI_API_KEY.")

    resultado, voz_usada = None, None
    if usar_gemini:
        voz = voz_pedida or GEMINI_VOZ
        try:
            cenas, partes = narrar_gemini(roteiro, pasta, voz, chave)
            resultado, voz_usada = (cenas, partes), f"gemini:{voz}"
        except Exception as e:  # qualquer falha: o vídeo inteiro cai para a voz gratuita (mantém uma voz só por vídeo)
            print(f"::warning::Gemini falhou ({e}); usando a voz gratuita Edge neste vídeo.")
            if a.motor == "gemini":
                raise
    if resultado is None:
        voz = voz_pedida if voz_pedida.endswith("Neural") else VOZ_EDGE
        resultado = asyncio.run(narrar_edge(roteiro, pasta, voz))
        voz_usada = f"edge:{voz}"

    cenas, partes = resultado
    juntar(partes, pasta, destino)
    (destino / "timeline.json").write_text(json.dumps({"voz": voz_usada, "cenas": cenas}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"pronto: {destino / 'narracao.m4a'} ({sum(c['dur'] for c in cenas):.1f} s, voz {voz_usada})")


if __name__ == "__main__":
    main()
