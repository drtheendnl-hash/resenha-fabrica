#!/usr/bin/env python3
"""Transcreve (com tempo de cada palavra) os mp3 de meme da pasta do Drive, só para o canal saber o que cada trilha diz.
Uso (Actions): python transcrever.py   -> imprime no log; nada fica no repositório."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import subprocess
import numpy as np
import drive
from faster_whisper import WhisperModel

m = WhisperModel("small", device="cpu", compute_type="int8")
for f in drive.listar():
    if not f["name"].lower().endswith(".mp3"):
        continue
    dst = pathlib.Path("/tmp") / "t.mp3"
    if not drive.baixa(f["name"], dst):
        continue
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(dst), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    audio = np.frombuffer(pcm, dtype=np.float32)
    segs, info = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=False)
    print("\n=====", f["name"], "dur", round(info.duration, 1))
    for s in segs:
        print(f"[{s.start:5.2f}-{s.end:5.2f}] {s.text.strip()}")
        print("   " + " ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words))
