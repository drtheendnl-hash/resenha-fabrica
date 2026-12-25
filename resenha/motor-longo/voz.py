"""Narração do vídeo longo: python3 voz.py <pasta do roteiro> <pasta de trabalho> [ids...]
Edge TTS (Antonio) com o tempo exato de cada palavra. Grava voz/<id>.wav (48 kHz, silêncio aparado) e voz/<id>.json."""
import asyncio, importlib.util, json, os, pathlib, re, subprocess, sys
import numpy as np
from scipy.io import wavfile
ca = "/root/.ccr/ca-bundle.crt"
if os.path.exists(ca):
    import certifi; certifi.where = lambda: ca
import edge_tts
rot = pathlib.Path(sys.argv[1]); W = pathlib.Path(sys.argv[2]); so = set(sys.argv[3:])
sp = importlib.util.spec_from_file_location("roteiro", rot / "roteiro.py"); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
V = W / "voz"; V.mkdir(parents=True, exist_ok=True)
VOZ = "pt-BR-AntonioNeural"; BASE = getattr(R, "VEL", 8); SR = 48000

async def fala(i, texto, op):
    diz = op.get("diz", texto); vel = BASE + op.get("vel", 0); tom = op.get("tom", 0)
    chave = json.dumps([diz, vel, tom, VOZ], ensure_ascii=False)
    j = V / f"{i}.json"
    if j.exists() and i not in so and json.loads(j.read_text()).get("chave") == chave: return
    for tent in range(5):
        try:
            c = edge_tts.Communicate(diz, VOZ, rate=f"{vel:+d}%", pitch=f"{tom:+d}Hz", boundary="WordBoundary")
            b = b""; w = []
            async for x in c.stream():
                if x["type"] == "audio": b += x["data"]
                elif x["type"] == "WordBoundary": w.append([x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7, x["text"]])
            if len(b) > 3000: break
        except Exception as e:  # noqa: BLE001
            print("  tentando de novo", i, e)
        await asyncio.sleep(2 * (tent + 1))
    else: raise SystemExit(f"voz falhou: {i}")
    (V / f"{i}.mp3").write_bytes(b)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(V / f"{i}.mp3"), "-ac", "1", "-ar", str(SR), str(V / f"{i}.wav")], check=True)
    _, x = wavfile.read(V / f"{i}.wav"); x = x.astype(np.float32) / 32768
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); on = np.where(e > .008)[0]
    a = max(0, on[0] - int(.03 * SR)); z = min(len(x), on[-1] + int(.09 * SR)); x = x[a:z]; ini = a / SR
    wavfile.write(V / f"{i}.wav", SR, (x * 32767).astype(np.int16))
    j.write_text(json.dumps({"chave": chave, "dur": len(x) / SR, "pal": [[round(p - ini, 3), round(q - ini, 3), t] for p, q, t in w]}, ensure_ascii=False))

async def tudo():
    for cap, _, _, _ in R.CAPS:
        for i, t, op in R.F[cap]: await fala(i, t, op)
asyncio.run(tudo())
tot = sum(json.loads((V / f"{i}.json").read_text())["dur"] for c in R.F for i, _, _ in R.F[c])
print("voz ok:", round(tot, 1), "s de fala")
