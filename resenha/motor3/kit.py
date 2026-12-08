"""Motor v3 — etapas comuns a todos os Shorts do Resenha FC. Cada kit (resenha/kit-<id>/monta.py) só descreve o vídeo
(falas, clipes por cena, efeitos, dados de publicação) e chama kit.rodar(CFG, etapa).

Etapas (na ordem do workflow resenha-v3.yml):
  preparar  copia cena.html e base.js para work/resenha/motor3/<id>/
  assets    escudos do repositório + clipes por cena (Pixabay, com filtro de tags) + folha de conferência dos clipes
  narra     voz Gemini (Cruz) e, se falhar, o vídeo inteiro com o Antonio (Edge)
  plano     cortes de 2–3 s por cena, eventos de som (whoosh das trocas é automático no mix), tremor nos impactos
  previa    mosaico com um quadro de cada cena
  pacote    grava resenha/publicar/<id>.json com status "aguardando" (só publica quando o Jonatan aprovar → "pronto")

Pastas no Actions: main/ = repositório (kits e motor3), work/ = branch resenha/rfc029 (escudos, biblioteca de clipes, publicar.py).
"""
import asyncio, json, math, os, pathlib, re, shutil, subprocess, sys, time, urllib.parse, urllib.request

W = pathlib.Path("work")
MOTOR3 = pathlib.Path(__file__).resolve().parent
UA = {"User-Agent": "ResenhaFC-shorts/1.0 (https://github.com/drtheendnl-hash/fabrica-shorts)"}

# Biblioteca antiga (work/resenha/videos): só o que é futebol de verdade. Conferido à mão em 22/11/2026.
BIBLIOTECA = {
    "estadio_1": "campo visto de drone", "estadio_2": "rede e trave", "estadio_3": "estádio por fora (drone)",
    "chute_1": "bola na grama", "chute_2": "gol pequeno e goleiro", "chute_3": "pé chutando bola",
    "gol_2": "jogo atrás do alambrado", "gol_3": "jogo amador", "torcida_1": "torcida de vermelho na rua",
    "torcida_2": "torcida azul (Lech Poznań)", "noite_1": "gramado",
}
# Nunca usar: não têm nada a ver com futebol (deserto com estante, cúpula de prédio, mulher no notebook) ou crianças.
BLOQUEADOS = {"noite_2", "noite_3", "torcida_3", "gol_1"}
# Pixabay: tags que eliminam o clipe (outro esporte, animação, coisa fora de contexto)
TAGS_RUINS = ("american football", "rugby", "basketball", "baseball", "tennis", "volleyball", "hockey", "golf", "cricket",
              "handball", "nfl", "beach", "toy", "cartoon", "animation", "animated", "3d", "render", "logo", "text",
              "christmas", "child", "kid", "baby", "dog", "cat", "game controller", "video game", "esports", "table soccer",
              "foosball", "fifa", "playstation", "candle", "wax", "birthday", "fireplace", "campfire", "bonfire", "matchstick",
              "lighter", "match stick", "romantic", "church", "religion", "meditation", "colosseum", "coliseum", "rome", "ruins", "ancient")
# contexto obrigatório nas tags: só palavras inequívocas de futebol ("match", "ball", "goal" sozinhas pegavam vela/fósforo/enfeite)
# Clipes do Pixabay que já passaram pelo filtro e não servem (conferidos à mão): estante no deserto (133080),
# vela (132767), cúpula/telhado de prédio (3148), chão de asfalto (34604). Os BLOQUEADOS da biblioteca entram pelo ID também.
IDS_RUINS = {133080, 132767, 3148, 34604, 272520}  # 272520: Coliseu de Roma (tag "stadium")
CONTEXTO = ("soccer", "football", "stadium", "referee", "fans", "supporters", "futebol", "ultras", "football fans")


def run(*a, **k):
    return subprocess.run(a, check=True, **k)


def get_json(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return json.load(r)


def baixar(url, destino, tentativas=4):
    for i in range(tentativas):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180) as r:
                destino.write_bytes(r.read())
            return True
        except Exception as e:  # noqa: BLE001
            espera = 4 + 6 * i
            if getattr(e, "code", 0) == 429:
                espera = int((getattr(e, "headers", {}) or {}).get("Retry-After", espera))
            print(f"  download falhou ({e}); espera {espera}s")
            time.sleep(espera)
    return False


def pasta(cfg):
    return W / "resenha" / "motor3" / cfg["id"]


# ---------------------------------------------------------------- preparar
def preparar(cfg, kit_dir):
    p = pasta(cfg)
    (p / "fotos").mkdir(parents=True, exist_ok=True)
    shutil.copy(kit_dir / "cena.html", p / "cena.html")
    shutil.copy(MOTOR3 / "base.js", p.parent / "base.js")
    shutil.copy(MOTOR3 / "pecas.js", p.parent / "pecas.js")
    for f in (kit_dir / "fotos").glob("*") if (kit_dir / "fotos").exists() else []:
        shutil.copy(f, p / "fotos" / f.name)
    for f in (kit_dir / "videos").glob("*.webm") if (kit_dir / "videos").exists() else []:
        run("ffmpeg", "-loglevel", "error", "-y", "-i", str(f), "-an", "-vf", "scale=720:1280:flags=lanczos,fps=30", "-c:v", "libx264",
            "-crf", "20", "-pix_fmt", "yuv420p", str(p / (f.stem + ".mp4")))
    print("pasta pronta:", p)


# ---------------------------------------------------------------- clipes
def pixabay(chave, busca, usados):
    """Melhor clipe para uma busca: {"q": "...", "exigir": [...]} → hit do Pixabay ou None.
    Exige contexto de futebol nas tags + pelo menos uma palavra de 'exigir'; descarta TAGS_RUINS e clipes já usados no vídeo."""
    qs = urllib.parse.urlencode({"key": chave, "q": busca["q"], "safesearch": "true", "per_page": 50, "video_type": "film"})
    hits = get_json(f"https://pixabay.com/api/videos/?{qs}").get("hits", [])
    exigir = [e.lower() for e in busca.get("exigir", [])]
    excluir = [e.lower() for e in busca.get("excluir", [])]  # tags que derrubam o clipe (ex.: flag, fans: evita torcida/bandeira de outro país)
    bons = []
    for h in hits:
        tags = h.get("tags", "").lower()
        if h["id"] in usados or any(r in tags for r in TAGS_RUINS) or h.get("duration", 0) < 4 or any(e in tags for e in excluir):
            continue
        if not any(c in tags for c in CONTEXTO) or (exigir and not any(e in tags for e in exigir)):
            continue
        v = h["videos"].get("medium") or {}
        if not v.get("url"):
            continue
        nota = 3 * sum(w in tags for w in busca["q"].lower().split()) + 2 * sum(e in tags for e in exigir)
        nota += 3 if v.get("height", 0) > v.get("width", 1) else 0  # vertical encaixa melhor no 9:16
        nota += math.log10(h.get("likes", 0) + 10) + min(h.get("duration", 0), 20) / 20
        bons.append((nota, h))
    bons.sort(key=lambda x: -x[0])
    return bons[0][1] if bons else None


# Mixkit (Stock Video Free License: uso comercial e YouTube liberados, atribuição não exigida). Os clipes NÃO ficam no repositório:
# são baixados na hora do render, pelo endereço público do próprio Mixkit. Escolhidos à mão em 29/11/2026 (sem crianças, sem marca).
MIXKIT = {
"estadio": [(4262, "estádio visto de cima")],
"gol": [(43499, "lance de gol"), (43495, "pênalti visto de trás do gol"), (43494, "pênalti em close"), (43492, "cobrança de pênalti")],
"bola": [(101290, "bola na grama sintética"), (101291, "bola rolando"), (101276, "bola no ar no treino")],
"jogo": [(43484, "um contra um"), (43481, "jogo entre dois times"), (43482, "jogo semiprofissional"), (43485, "jogo semiprofissional 2"), (43483, "um contra um 2"), (41372, "jogo visto de cima")],
"torcida": [(43479, "time comemorando em roda")],
}

def mixkit(cat, p, usados, cred):
    """Próximo clipe livre da categoria (estadio, gol, bola, jogo, torcida) que ainda não foi usado neste vídeo; baixa em 720p."""
    for cid, desc in MIXKIT.get(cat, []):
        if cid in usados:
            continue
        nome = f"mx{cid}"
        if (p / f"{nome}.mp4").exists() or baixar(f"https://assets.mixkit.co/videos/{cid}/{cid}-720.mp4", p / f"{nome}.mp4"):
            usados.add(cid)
            cred.append(f"- Clipe {nome}: Mixkit #{cid} ({desc}) — Mixkit Stock Video Free License")
            return nome
    return None

def clipes(cfg, p, cred, kit_dir=None):
    """Para cada cena com vídeo: tenta as buscas do Pixabay; o que faltar sai da biblioteca conferida (nunca dos BLOQUEADOS)."""
    chave = os.environ.get("PIXABAY_API_KEY", "")
    lib = W / "resenha" / "videos"
    cred_lib = json.loads((lib / "creditos.json").read_text()) if (lib / "creditos.json").exists() else {}
    usados, mapa, origem = set(IDS_RUINS), {}, {}
    usados_mx = set()
    usados_bc = set()
    usados |= {c.get("pixabay_id") for n, c in cred_lib.items() if n[:-4] in BLOQUEADOS}
    id_lib = {n[:-4]: c.get("pixabay_id") for n, c in cred_lib.items()}
    for cena, info in cfg["clipes"].items():
        nomes = []
        # clipes externos escolhidos pelo Jonatan (RISCO ACEITO por ele, ver LEIAME): arquivos em resenha/kit-<id>/externos/
        for it in (cfg.get("externos", {}).get(str(cena), []) if kit_dir else []):
            # item: "arquivo.mp4" ou {"arq": "arquivo.mp4", "ini": 12.5, "dur": 3}; procura na pasta externos/ do kit e, depois, na pasta do Drive (drive.py)
            arq, ini, dur = (it, None, 3.0) if isinstance(it, str) else (it["arq"], it.get("ini"), float(it.get("dur", 3.0)))
            pct = 0.35 if isinstance(it, str) else float(it.get("pct", 0.35))  # sem "ini": ponto do vídeo (0 a 1) de onde sai o trecho
            src = pathlib.Path(kit_dir) / "externos" / arq
            if not src.exists():
                try:
                    import drive
                    src = drive.baixa(arq, p / f"_drive_{arq}")
                except Exception as e:  # noqa: BLE001
                    print("  Drive falhou", arq, e); src = None
            if not src or not pathlib.Path(src).exists():
                print(f"  AVISO: clipe externo '{arq}' não encontrado (nem na pasta do kit, nem no Drive)"); continue
            if ini is None:  # sem tempo informado: pega o trecho em 'pct' do vídeo (padrão 35%)
                tot = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                                           capture_output=True, text=True).stdout.strip() or 0)
                ini = max(0.0, min(tot * pct, tot - dur - 0.2))
            nome = f"ex{len(nomes)}_{cena}"
            try:
                run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(ini), "-i", str(src), "-t", str(dur), "-vf", "scale=-2:1920", "-an",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(p / f"{nome}.mp4"))
            except Exception as e:  # noqa: BLE001
                print("  clipe externo falhou", arq, e); continue
            if str(src).startswith(str(p)):
                pathlib.Path(src).unlink()  # o arquivo inteiro baixado do Drive não fica no disco
            nomes.append(nome); origem[nome] = "EXTERNO (risco aceito)"
            cred.append(f"- Clipe externo {nome}: trecho de {dur:g}s de '{arq}', fornecido pelo canal; uso por conta e risco do Resenha FC (não é de banco licenciado).")
        for k, busca in enumerate(info.get("buscas", []) if not nomes else []):
            if not chave:
                break
            try:
                h = pixabay(chave, busca, usados)
            except Exception as e:  # noqa: BLE001
                print("  busca falhou", busca["q"], e); h = None
            time.sleep(1.0)
            if not h:
                print(f"  cena {cena}: nada bom para '{busca['q']}'")
                continue
            nome = f"px{h['id']}"
            if (p / f"{nome}.mp4").exists() or baixar(h["videos"]["medium"]["url"], p / f"{nome}.mp4"):
                usados.add(h["id"]); nomes.append(nome); origem[nome] = f"Pixabay #{h['id']} · busca '{busca['q']}'"
                cred.append(f"- Clipe {nome}: Pixabay #{h['id']} ({h.get('user')}) {h.get('pageURL')} — Pixabay Content License")
        for r in (info.get("reserva", []) if not nomes else []):
            if len(nomes) >= max(2, len(info.get("buscas", []))):
                break
            if r.startswith("mixkit:"):
                n = mixkit(r.split(":", 1)[1], p, usados_mx, cred)
                if n:
                    nomes.append(n); origem[n] = "Mixkit (licença livre)"
                continue
            if r.split(":", 1)[0] in ("commons", "pexels"):  # bancos novos (bancos.py): licença conferida por código, crédito no creditos.md
                try:
                    import bancos
                    fonte, q = r.split(":", 1)
                    n = (bancos.commons_video if fonte == "commons" else bancos.pexels_video)(q, p, cred, usados_bc)
                except Exception as e:  # noqa: BLE001
                    print("  banco falhou", r, e); n = None
                if n:
                    nomes.append(n); origem[n] = f"{r.split(':', 1)[0].capitalize()} (licença conferida)"
                continue
            if r in BLOQUEADOS or r not in BIBLIOTECA or not (lib / f"{r}.mp4").exists() or id_lib.get(r) in usados:
                continue  # inclui: o mesmo clipe já baixado do Pixabay nesta cena ou em outra
            usados.add(id_lib.get(r))
            shutil.copy(lib / f"{r}.mp4", p / f"{r}.mp4"); nomes.append(r); origem[r] = f"biblioteca · {BIBLIOTECA[r]}"
            c = cred_lib.get(f"{r}.mp4", {})
            linha = f"- Clipe {r}: Pixabay #{c.get('pixabay_id', '?')} ({c.get('autor', '?')}) {c.get('pagina', '')} — Pixabay Content License"
            if linha not in cred:
                cred.append(linha)
        mapa[str(cena)] = nomes
        print(f"cena {cena}:", nomes)
    (p / "clipes.json").write_text(json.dumps(mapa, ensure_ascii=False))
    folha_clipes(p, mapa, origem)


def folha_clipes(p, mapa, origem):
    """conferencia.jpg: um quadro de cada clipe escolhido, com cena e origem — para o Jonatan bater o olho antes de aprovar."""
    from PIL import Image, ImageDraw, ImageFont
    itens = [(c, n) for c, ns in mapa.items() for n in ns]
    if not itens:
        return
    col = 4; lin = math.ceil(len(itens) / col); S = Image.new("RGB", (col * 270, lin * 520), (12, 16, 19)); dr = ImageDraw.Draw(S)
    try:
        fonte = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 17)
    except Exception:  # noqa: BLE001
        fonte = ImageFont.load_default()
    for k, (c, n) in enumerate(itens):
        q = p / f"_q_{n}.jpg"
        run("ffmpeg", "-loglevel", "error", "-y", "-ss", "1.5", "-i", str(p / f"{n}.mp4"), "-frames:v", "1",
            "-vf", "scale=270:480:force_original_aspect_ratio=increase,crop=270:480", str(q))
        x, y = (k % col) * 270, (k // col) * 520
        S.paste(Image.open(q), (x, y)); q.unlink()
        dr.text((x + 6, y + 484), f"cena {c}: {n}", fill=(255, 210, 31), font=fonte)
        dr.text((x + 6, y + 502), origem.get(n, "")[:30], fill=(242, 241, 234), font=fonte)
    S.save(p / "conferencia.jpg", quality=86)
    print("conferencia.jpg ok:", len(itens), "clipes")


def assets(cfg, kit_dir):
    from PIL import Image
    p = pasta(cfg); fotos = p / "fotos"
    cred = [f"# Créditos do {cfg['id']}", ""]
    for cod in cfg.get("escudos", []):
        src = W / "resenha" / "escudos" / f"{cod}_w.png"
        if src.exists():
            Image.open(src).convert("RGBA").save(fotos / f"{cod}.png")
        else:
            print("AVISO: falta escudo", src)
    if cfg.get("escudos"):
        cred.append("- Escudos: uso editorial/informativo (ver resenha/escudos/creditos.json).")
    # escudos que não estão no repositório: imagem principal do artigo da Wikipédia (uso editorial), como no rfc029
    for cod, titulo in cfg.get("escudos_wiki", {}).items():
        ok = False
        for lang in ("pt", "en", "es"):
            try:
                d = get_json(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
                    {"action": "query", "format": "json", "titles": titulo, "prop": "pageimages", "piprop": "thumbnail",
                     "pithumbsize": 600, "redirects": 1}))
                for pg in (d.get("query") or {}).get("pages", {}).values():
                    th = pg.get("thumbnail", {}).get("source")
                    if th and baixar(th, fotos / f"{cod}_raw"):
                        Image.open(fotos / f"{cod}_raw").convert("RGBA").save(fotos / f"{cod}.png")
                        (fotos / f"{cod}_raw").unlink(); ok = True
                        cred.append(f"- Escudo {titulo}: Wikipédia ({lang}), uso editorial/informativo.")
                        break
            except Exception as e:  # noqa: BLE001
                print("  escudo falhou", cod, lang, e)
            time.sleep(1.0)
            if ok:
                break
        print(f"escudo {cod} ({titulo}):", "ok" if ok else "FALHOU (a cena mostra a sigla)")
    # fotos de bancos de licença segura (Commons, Openverse, Pexels): {"nome": {"fonte": "commons", "q": "busca"}} → fotos/<nome>.jpg
    for nome, info in cfg.get("fotos_banco", {}).items():
        try:
            import bancos
            r = bancos.foto(info.get("fonte", "commons"), info["q"], fotos, nome, cred)
        except Exception as e:  # noqa: BLE001
            print("  foto_banco falhou", nome, e); r = None
        print(f"foto {nome} ({info['q']}):", "ok" if r else "NADA ENCONTRADO (a cena segue sem a foto)")
    # retratos reais (jogador, técnico, time, jogo): foto da matéria citada e/ou Commons → fotos/<nome>.jpg (liberado pelo Jonatan em 03/12/2026)
    for nome, info in cfg.get("retratos", {}).items():
        try:
            import bancos
            r = bancos.retrato(info, fotos, nome, cred)
        except Exception as e:  # noqa: BLE001
            print("  retrato falhou", nome, e); r = None
        print(f"retrato {nome}:", "ok" if r else "NÃO ENCONTRADO (a cena mostra o escudo no lugar)")
    clipes(cfg, p, cred, kit_dir)
    cred.append("- Voz: IA (Gemini Cruz ou Edge Antonio). Gráficos, trilha e efeitos: gerados por código.")
    (p / "creditos.md").write_text("\n".join(cred) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- narração
def narra(cfg):
    out = W / "resenha" / "narracao" / cfg["id"]
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    modo = os.environ.get("VOZ_MODO", "auto")  # auto | gemini | edge
    if modo != "edge":
        try:
            sys.path.insert(0, str(pathlib.Path("main") / "motor"))
            import narrar
            chave = os.environ.get("GEMINI_API_KEY", "")
            if not chave:
                raise RuntimeError("sem GEMINI_API_KEY")
            for i, t in enumerate(cfg["linhas"], 1):
                wav = out / f"{i:02d}.wav"
                narrar.gemini_cena(t, narrar.GEMINI_VOZ, chave, wav)
                run("ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1", "-b:a", "128k", str(out / f"{i:02d}.mp3"))
                wav.unlink(); print("fala", i, "ok (Gemini)")
            print("voz: gemini", narrar.GEMINI_VOZ); return
        except Exception as e:  # noqa: BLE001
            if modo == "gemini":
                sys.exit(f"Gemini falhou ({str(e)[:200]}); modo gemini estrito.")
            print(f"::warning::Gemini falhou ({str(e)[:200]}); narrando o Short inteiro com o Antonio.")
            shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    import edge_tts
    voz, ritmo = "pt-BR-AntonioNeural", "+15%"
    c = W / "resenha" / "narracao.json"
    if c.exists():
        j = json.loads(c.read_text(encoding="utf-8")); voz, ritmo = j.get("voz", voz), j.get("ritmo", ritmo)

    async def go():
        for i, t in enumerate(cfg["linhas"], 1):
            for k in range(5):  # o serviço do Edge às vezes não devolve áudio; tenta de novo antes de desistir
                try:
                    await edge_tts.Communicate(t, voz, rate=ritmo).save(str(out / f"{i:02d}.mp3")); print("fala", i, "ok"); break
                except Exception as e:  # noqa: BLE001
                    if k == 4:
                        raise
                    print(f"  Edge falhou na fala {i} ({type(e).__name__}); nova tentativa em {5 * (k + 1)} s")
                    await asyncio.sleep(5 * (k + 1))
    asyncio.run(go()); print("voz:", voz, ritmo)


# ---------------------------------------------------------------- plano
IMPACTOS = {"impacto", "boom", "vineboom", "cartao", "tapa"}


def plano(cfg):
    p = pasta(cfg)
    R = json.loads((p / "tempos.json").read_text())["R"]
    mapa = json.loads((p / "clipes.json").read_text()) if (p / "clipes.json").exists() else {}
    cortes = []
    for cena, nomes in mapa.items():
        i = int(cena); nomes = [n for n in nomes if (p / f"{n}.mp4").exists()]
        if not nomes:
            print("AVISO: cena", i, "sem clipes (fica só o gráfico)"); continue
        a, b = R[i], R[i + 1]
        n = max(1, round((b - a) / cfg.get("corte", 2.4))); passo = (b - a) / n
        for k in range(n):
            cortes.append([round(a + k * passo, 3), round(a + (k + 1) * passo, 3), nomes[k % len(nomes)] + ".mp4", round(.6 + 1.7 * (k // len(nomes)), 2)])
    (p / "plano.json").write_text(json.dumps({"dur": R[-1], "cortes": cortes, "grade": cfg.get("grade", "neutro")}))
    ev, imp = [], []
    for e in cfg["efeitos"]:
        i, f, nome, g = e[:4]
        t = round(R[i] + f * (R[i + 1] - R[i]), 3)
        ev.append([t, nome, g] + list(e[4:]))
        if nome in IMPACTOS and g >= .55:
            imp.append(t)
    ev.sort(key=lambda x: x[0])
    (p / "eventos.json").write_text(json.dumps(ev))
    s = (p / "cena.html").read_text()
    s = re.sub(r"/\*IMP\*/.*?/\*FIMIMP\*/", "/*IMP*/" + json.dumps(sorted(imp)) + "/*FIMIMP*/", s)
    (p / "cena.html").write_text(s)
    print("cortes:", len(cortes), "eventos:", len(ev), "impactos:", len(imp), "duração:", R[-1])


# ---------------------------------------------------------------- prévia e pacote
def previa(cfg):
    from PIL import Image
    p = pasta(cfg); R = json.loads((p / "tempos.json").read_text())["R"]; ims = []
    for i in range(len(R) - 1):
        t = R[i] + .8 * (R[i + 1] - R[i]); f = p / f"q{i}.jpg"
        run("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(p / "final.mp4"), "-frames:v", "1", str(f))
        ims.append(Image.open(f).resize((270, 480)))
    col = 4; S = Image.new("RGB", (270 * col, 480 * math.ceil(len(ims) / col)))
    for i, im in enumerate(ims):
        S.paste(im, ((i % col) * 270, (i // col) * 480))
    S.save(p / "previa.jpg", quality=88); print("previa ok")


def pacote(cfg):
    """Grava o pedido de publicação na branch resenha/<id> com status 'aguardando' (o publicar.py ignora até virar 'pronto')."""
    pub = dict(cfg["publicar"]); pub.update(id=cfg["id"], video=f"resenha/publicar/{cfg['id']}.mp4", quando=cfg.get("quando", "agora"), status="aguardando")
    pub["descricao"] = pub["descricao"].rstrip()  # créditos curtos: a descrição do CFG já traz a linha de fontes/IA (decisão de 22/11/2026)
    destino = W / "resenha" / "publicar" / f"{cfg['id']}.json"; destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(pub, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("pacote:", destino)


# ---------------------------------------------------------------- CTA final (seguir / curtir / compartilhar)
# Todo Short novo termina com uma cena de CTA (decisão de 23/11/2026). O kit escreve a fala ligada ao roteiro em
# CFG["cta"] = {"tipo": "seguir"|"curtir"|"compartilhar"|"todos", "fala": "..."}; sem isso entra um texto padrão
# (alternado pelo id). Só vale para cenas feitas com pecas.js (iniciarPecas); "cta": False desliga.
CTA_PADRAO = [
    ("seguir", "Curtiu? Segue o Resenha FC. É de graça, não pede cartão e ajuda demais o canal."),
    ("curtir", "Se aprendeu alguma coisa, deixa o like. Não custa nada e ajuda o canal a crescer."),
    ("compartilhar", "Manda esse vídeo pro amigo que vive discutindo futebol. É de graça e ajuda o canal."),
    ("todos", "Ajuda o Resenha FC: curte, segue e manda pros amigos. É de graça e não precisa de cartão."),
]


def com_cta(cfg, kit_dir):
    if cfg.get("cta") is False or "iniciarPecas(" not in (kit_dir / "cena.html").read_text(encoding="utf-8"):
        return cfg, None
    c = cfg.get("cta") or {}
    tipo, fala = CTA_PADRAO[sum(map(ord, cfg["id"])) % len(CTA_PADRAO)]
    cta = {"tipo": c.get("tipo", tipo), "fala": c.get("fala", fala)}
    novo = dict(cfg); novo["linhas"] = list(cfg["linhas"]) + [cta["fala"]]
    n = len(cfg["linhas"])  # índice da cena de CTA
    novo["efeitos"] = list(cfg["efeitos"]) + [(n, .06, "pop", .5), (n, .3, "pop", .5, -.3), (n, .5, "pop", .5, .3), (n, .7, "ding", .45)]
    return novo, cta


def rodar(cfg, kit_dir, etapa):
    kit_dir = pathlib.Path(kit_dir)
    cfg, cta = com_cta(cfg, kit_dir)
    if etapa == "preparar":
        preparar(cfg, kit_dir)
        if cta:
            c = pasta(cfg) / "cena.html"; s = c.read_text(encoding="utf-8")
            c.write_text(s.replace("iniciarPecas(", "window.CTA_FINAL=" + json.dumps(cta, ensure_ascii=False) + ";iniciarPecas(", 1), encoding="utf-8")
            print("CTA final:", cta["tipo"], "·", cta["fala"])
        return
    {"preparar": lambda: preparar(cfg, kit_dir), "assets": lambda: assets(cfg, kit_dir), "narra": lambda: narra(cfg),
     "plano": lambda: plano(cfg), "previa": lambda: previa(cfg), "pacote": lambda: pacote(cfg)}[etapa]()
