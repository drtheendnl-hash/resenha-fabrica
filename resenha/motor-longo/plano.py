"""Linha do tempo do vídeo longo: python3 plano.py <roteiro> <trabalho> → tempos.json e tempos.js
Alinha a palavra falada (Edge) com a palavra escrita na legenda e monta os grupos de legenda."""
import difflib, importlib.util, json, pathlib, re, sys, unicodedata
rot = pathlib.Path(sys.argv[1]); W = pathlib.Path(sys.argv[2])
sp = importlib.util.spec_from_file_location("roteiro", rot / "roteiro.py"); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
GAP = .17; CARD = 2.0; INI = .35; FINAL = getattr(R, "FINAL", 5.0)
def n(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())

def alinha(texto, diz, pal, dur):
    """tempo [ini, fim] para cada palavra escrita"""
    td = [x for x in diz.split() if n(x)]; tp = [n(p[2]) for p in pal]
    tempo = [None] * len(td); k = 0
    for i, w in enumerate(td):
        for j in range(k, min(k + 4, len(pal))):
            if tp[j] == n(w) or (tp[j] and n(w).startswith(tp[j])) or (n(w) and tp[j].startswith(n(w))):
                tempo[i] = [pal[j][0], pal[j][1]]; k = j + 1; break
    # buracos: divide o espaço entre os vizinhos
    i = 0
    while i < len(td):
        if tempo[i] is None:
            j = i
            while j < len(td) and tempo[j] is None: j += 1
            a = tempo[i - 1][1] if i else 0; b = tempo[j][0] if j < len(td) else dur
            for q in range(i, j): tempo[q] = [a + (b - a) * (q - i) / (j - i), a + (b - a) * (q - i + 1) / (j - i)]
            i = j
        i += 1
    tt = texto.split(); a = [n(x) for x in tt]; b = [n(x) for x in td]; out = [None] * len(tt)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            for q in range(i2 - i1): out[i1 + q] = tempo[j1 + q]
        elif i2 > i1:
            x = tempo[j1][0] if j1 < len(td) else dur; y = tempo[max(j1, j2 - 1)][1] if j2 > j1 else x
            for q in range(i1, i2): out[q] = [x + (y - x) * (q - i1) / (i2 - i1), x + (y - x) * (q - i1 + 1) / (i2 - i1)]
    return [[round(o[0], 3), round(o[1], 3), w] for o, w in zip(out, tt)]

def grupos(ws, lim=42):
    """corta por pontuação e divide as orações compridas em partes parecidas (nada de palavra sozinha na tela)"""
    tam = lambda xs: len(" ".join(x[2] for x in xs))
    or_ = []; cur = []
    for k, w in enumerate(ws):
        cur.append(w)
        if re.search(r"[.!?:]$", w[2]) or (w[2].endswith(",") and tam(cur) >= 16 and tam(ws[k + 1:]) > 8): or_.append(cur); cur = []
    if cur: or_.append(cur)
    j = []
    for o in or_:  # oração curta gruda na anterior da mesma frase
        if j and tam(j[-1]) + tam(o) + 1 <= lim and not re.search(r"[.!?:]$", j[-1][-1][2]): j[-1] = j[-1] + o
        else: j.append(o)
    out = []
    for o in j:
        q = -(-tam(o) // lim); alvo = tam(o) / q; cur = []
        for w in o:
            if cur and q > 1 and tam(cur) + len(w[2]) / 2 > alvo: out.append(cur); cur = []; q -= 1
            cur.append(w)
        out.append(cur)
    return out

t = INI; caps = []; falas = []
for c, meses, et, tit in R.CAPS:
    cap = dict(id=c, meses=meses, etiqueta=et, titulo=tit, ini=0 if not caps else t)
    if et: cap["card"] = [t, t + CARD]; t += CARD + .12
    for i, txt, op in R.F[c]:
        v = json.loads((W / "voz" / f"{i}.json").read_text())
        ws = alinha(txt, op.get("diz", txt), v["pal"], v["dur"])
        ws = [[round(a + t, 3), round(b + t, 3), w] for a, b, w in ws]
        falas.append(dict(id=i, cap=c, ini=round(t, 3), fim=round(t + v["dur"], 3), pal=ws, leg=grupos(ws)))
        t += v["dur"] + op.get("pausa", GAP)
    cap["fim"] = t; caps.append(cap)
caps[-1]["fim"] = t + FINAL
for a, b in zip(caps, caps[1:]): b["ini"] = a["fim"]
for c in caps:  # tudo em quadros inteiros, para os pedaços emendarem sem salto
    c["ini"] = round(round(c["ini"] * 30) / 30, 4); c["fim"] = round(round(c["fim"] * 30) / 30, 4)
D = dict(dur=caps[-1]["fim"], fala_fim=t, caps=caps, falas=falas)
(W / "tempos.json").write_text(json.dumps(D, ensure_ascii=False, indent=1)); (W / "tempos.js").write_text("window.TP=" + json.dumps(D, ensure_ascii=False) + ";")
print("duração %d:%04.1f" % (D["dur"] // 60, D["dur"] % 60)); [print("  %-4s %6.1f  %s" % (c["id"], c["ini"], c["titulo"])) for c in caps]
