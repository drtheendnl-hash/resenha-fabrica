#!/usr/bin/env python3
"""Estudo dos vídeos-modelo de meme (pasta MODELOS VIDEOS MEMES do Drive): para cada vídeo gera
  - folhas de quadros com tempo (4 por segundo), para ver cortes, zoom, legenda e congelados;
  - cortes.txt (tempos dos cortes de cena), fala.txt (palavras com tempo, Whisper) e energia (0,25 s).
Tudo vai para a pasta out/ (artifact privado de 1 dia); nada fica no repositório público."""
import os, pathlib, re, subprocess, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import drive
from PIL import Image

MAX_MB = float(os.environ.get("MAX_MB", "80")); FPS = os.environ.get("FPS", "4"); SO = os.environ.get("SO", "").lower()
out = pathlib.Path("../../out"); out.mkdir(exist_ok=True)
arqs = [f for f in drive.listar() if f["mimeType"].startswith("video/") or f["name"].lower().endswith((".mp4", ".webm", ".mov", ".mkv"))]
print("TODOS OS ARQUIVOS:")
for f in drive.listar():
    print(f"  {f['mimeType']:22} {int(f.get('size', 0)) / 1e6:7.1f} MB  {f['name']}")
print("VÍDEOS NA PASTA:")
for f in arqs:
    print(f"  {int(f.get('size', 0)) / 1e6:7.1f} MB  {f['name']}")
mod = None
for i, f in enumerate(arqs):
    mb = int(f.get("size", 0)) / 1e6
    if mb > MAX_MB or (SO and SO not in f["name"].lower()):
        continue
    nome = re.sub(r"[^a-z0-9]+", "-", f["name"].lower())[:28].strip("-") + f"-{i}"
    d = out / nome; d.mkdir(exist_ok=True)
    src = drive.baixa(f["name"], pathlib.Path("/tmp/m.bin"))
    if not src:
        continue
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip())
    wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip()
    (d / "info.txt").write_text(f"{f['name']}\n{wh} dur={dur:.2f}s\n")
    print(f"\n=== {f['name']} {wh} {dur:.1f}s")
    janelas = os.environ.get("JANELAS", "").strip()
    if janelas:   # só quadros finos (5/s) nas janelas pedidas, ex.: "17-20,44-48"; sem cortes nem fala
        cond = "+".join(f"between(t,{a},{b})" for a, b in (j.split("-") for j in janelas.split(",")))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf",
                        f"select='({cond})*isnan(prev_selected_t)+({cond})*gte(t-prev_selected_t,{1 / float(FPS):.3f})',scale=270:-2,drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='%{{pts\\:flt}}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6",
                        "-vsync", "vfr", str(d / "q_%04d.jpg")], check=True)
        fr = sorted(d.glob("q_*.jpg")); cols, lin = 6, 4
        for k in range(0, len(fr), cols * lin):
            lote = fr[k:k + cols * lin]; w, h = Image.open(lote[0]).size
            S = Image.new("RGB", (cols * w, lin * h))
            for j, q in enumerate(lote):
                S.paste(Image.open(q), ((j % cols) * w, (j // cols) * h))
            S.save(d / f"folha_{k // (cols * lin) + 1}.jpg", quality=82)
        for q in fr:
            q.unlink()
        continue
    # cortes de cena
    r = subprocess.run(["ffmpeg", "-i", str(src), "-vf", "select='gt(scene,0.22)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    cortes = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r)]
    (d / "cortes.txt").write_text(" ".join(f"{c:.2f}" for c in cortes)); print("cortes:", " ".join(f"{c:.2f}" for c in cortes))
    # quadros
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf", f"fps={FPS},scale=270:-2,drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='%{{pts\\:flt}}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6", str(d / "q_%04d.jpg")], check=True)
    fr = sorted(d.glob("q_*.jpg")); cols, lin = 6, 4
    for k in range(0, len(fr), cols * lin):
        lote = fr[k:k + cols * lin]; w, h = Image.open(lote[0]).size
        S = Image.new("RGB", (cols * w, lin * h))
        for j, q in enumerate(lote):
            S.paste(Image.open(q), ((j % cols) * w, (j // cols) * h))
        S.save(d / f"folha_{k // (cols * lin) + 1}.jpg", quality=82)
    for q in fr:
        q.unlink()
    # áudio: energia e fala
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(src), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, dtype=np.float32); n = 4000
    (d / "energia.txt").write_text(" ".join(f"{float(np.sqrt(np.mean(a[i:i + n] ** 2))) * 100:.0f}" for i in range(0, len(a) - n, n)))
    if len(a) > 16000:
        if mod is None:
            from faster_whisper import WhisperModel
            mod = WhisperModel(os.environ.get("MODELO", "medium"), device="cpu", compute_type="int8")
        segs, _ = mod.transcribe(a, language="pt", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False,
                                 no_speech_threshold=0.95, log_prob_threshold=-3.0, temperature=[0.0, 0.3, 0.6])
        linhas = []
        for s in segs:
            linhas.append(f"[{s.start:5.2f}-{s.end:5.2f}] {s.text.strip()}\n   " + " ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words))
        (d / "fala.txt").write_text("\n".join(linhas)); print("\n".join(linhas))
