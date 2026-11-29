"""Motor v3 — monta bg.mp4 (1080x1920, 30 fps, sem áudio) a partir do plano de cortes, COM transições entre clipes.
Uso: python3 fundo.py <pasta>
Lê <pasta>/plano.json: {"dur": 45.7, "cortes": [[ini, fim, "clipe.mp4", offset], ...], "grade": "vermelho"|"verde"|"azul"|"neutro"}
Diferenças para o v2 (que emendava os clipes a seco):
- entre dois clipes seguidos entra uma transição xfade curta (0,28 s) CENTRADA no instante do corte, alternando estilos
  (deslize, zoom, desfoque, círculo); para/de trecho preto (onde o gráfico cobre tudo) é um fade rápido; os tempos do plano não mudam;
- cada clipe tem movimento de câmera (zoom in/out + leve pan alternados), cor tratada (contraste, saturação, tom do time) e vinheta;
- grava <pasta>/cortes.json com o instante de cada transição (o mix.py põe um whoosh em cada uma)."""
import json, pathlib, subprocess, sys, tempfile

TD = 0.28  # duração da transição entre clipes
ESTILOS = ["smoothleft", "zoomin", "smoothup", "hblur", "smoothright", "circleopen", "slideup", "fadewhite"]
GRADES = {  # colorbalance (sombras/médios) + eq
    "vermelho": "colorbalance=rs=.10:gs=-.03:bs=-.05:rm=.06:bm=-.04,eq=saturation=1.18:contrast=1.08",
    "verde": "colorbalance=gs=.07:rs=-.03:bm=-.02,eq=saturation=1.15:contrast=1.07",
    "azul": "colorbalance=bs=.10:rs=-.04:bm=.05,eq=saturation=1.12:contrast=1.07",
    "neutro": "eq=saturation=1.12:contrast=1.06",
}


def ff(*a):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *a], check=True)


def main():
    d = pathlib.Path(sys.argv[1])
    plano = json.loads((d / "plano.json").read_text())
    dur = plano["dur"]
    grade = GRADES.get(plano.get("grade", "neutro"), GRADES["neutro"])
    cortes = sorted(plano["cortes"])
    # 1) lista de segmentos contínuos (clipe ou preto), sem buracos
    segs, t = [], 0.0
    for a, b, clipe, off in cortes:
        if a > t + .01:
            segs.append([t, a, None, 0])
        segs.append([a, b, clipe, off])
        t = b
    if t < dur - .01:
        segs.append([t, dur, None, 0])
    tmp = pathlib.Path(tempfile.mkdtemp(dir=d))
    arquivos = []
    for k, (a, b, clipe, off) in enumerate(segs):
        # transição centrada no corte: cada segmento ganha meia transição antes (cabeça) e depois (cauda)
        L = b - a + (TD / 2 if k > 0 else 0) + (TD / 2 if k < len(segs) - 1 else 0)
        f = tmp / f"s{k:03d}.mp4"
        if clipe is None:
            ff("-f", "lavfi", "-i", f"color=c=0x0C1013:s=1080x1920:r=30:d={L:.3f}", "-c:v", "libx264", "-preset", "veryfast",
               "-pix_fmt", "yuv420p", str(f))
        else:
            i = k % 4
            s0, s1 = ((1.06, 1.16), (1.16, 1.06), (1.10, 1.18), (1.18, 1.10))[i]
            px = (-1, 1, 1, -1)[i] * 26  # pan horizontal (px ao longo do corte)
            vf = (f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                  f"scale=w='trunc(1080*({s0}+({s1}-{s0})*t/{L:.3f})/2)*2':h=-2:eval=frame,"
                  f"crop=1080:1920:x='(iw-1080)/2+{px}*(t/{L:.3f}-.5)':y='(ih-1920)/2',"
                  f"{grade},vignette=PI/4.6,unsharp=5:5:.6,fps=30,format=yuv420p")
            ff("-stream_loop", "-1", "-ss", str(off), "-i", str(d / clipe), "-t", f"{L:.3f}", "-vf", vf, "-an",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", str(f))
        arquivos.append(f)
    # 2) encadeia com xfade; offset = início nominal do segmento seguinte - os tempos do plano ficam intactos
    if len(arquivos) == 1:
        ff("-i", str(arquivos[0]), "-c:v", "copy", str(d / "bg.mp4"))
        (d / "cortes.json").write_text("[]")
        return
    entradas, partes, trans = [], [], []
    for f in arquivos:
        entradas += ["-i", str(f)]
    for k in range(len(arquivos)):
        partes.append(f"[{k}:v]settb=AVTB,fps=30,format=yuv420p[v{k}]")
    atual, n_clipe = "v0", 0
    for k in range(1, len(segs)):
        a = segs[k][0]
        preto = segs[k][2] is None or segs[k - 1][2] is None
        estilo = "fade" if preto else ESTILOS[n_clipe % len(ESTILOS)]
        if not preto:
            n_clipe += 1
        off = max(0.0, a - TD / 2)  # a transição vai de a-TD/2 a a+TD/2
        saida = f"x{k}"
        partes.append(f"[{atual}][v{k}]xfade=transition={estilo}:duration={TD}:offset={off:.3f}[{saida}]")
        atual = saida
        trans.append({"t": round(a, 3), "estilo": estilo, "preto": preto})
    filtro = ";".join(partes)
    ff(*entradas, "-filter_complex", filtro, "-map", f"[{atual}]", "-t", f"{dur:.3f}", "-c:v", "libx264", "-preset", "veryfast",
       "-crf", "19", "-r", "30", "-pix_fmt", "yuv420p", str(d / "bg.mp4"))
    (d / "cortes.json").write_text(json.dumps(trans))
    print("bg.mp4 ok:", len(segs), "segmentos,", sum(1 for x in trans if not x["preto"]), "transições entre clipes")


if __name__ == "__main__":
    main()
