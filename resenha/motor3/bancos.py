#!/usr/bin/env python3
"""Bancos de imagem e vídeo de licença segura para o motor v3.1 (Resenha FC).

Regra do canal: só entra o que tem licença que permite uso comercial no YouTube, com a licença conferida por código e o
crédito gravado em creditos.md. Nunca imagem ou vídeo "achado na internet" sem licença, nem transmissão de TV.

Fontes (todas conferidas por API):
  commons  Wikimedia Commons — vídeos e fotos; aceita CC0, domínio público e CC BY (sem SA/NC/ND, sem "uso justo": BY-SA exigiria licenciar o vídeo inteiro igual).
           Vídeos: só os marcados como "obra própria" do autor (evita transmissão de TV enviada por engano).
  pexels   Pexels Videos/Photos — licença Pexels (uso comercial livre); precisa de PEXELS_API_KEY (grátis).
  openverse Openverse (imagens) — só CC0, domínio público e CC BY.
  (Pixabay e Mixkit continuam no kit.py.)

No kit: "clipes": {"3": {"reserva": ["commons:goal kick football", "pexels:soccer goalkeeper"]}}
        "fotos_banco": {"estadio": {"fonte": "commons", "q": "estádio vazio", "arquivo": "estadio"}}  → fotos/estadio.jpg
Cada função devolve o nome do arquivo baixado e acrescenta o crédito em cred; se nada serve, devolve None (o kit segue sem quebrar).
"""
import html
import json
import os
import pathlib
import re
import subprocess
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "ResenhaFC-shorts/1.0 (https://github.com/drtheendnl-hash/resenha-fabrica)"}
COMMONS = "https://commons.wikimedia.org/w/api.php"
LICENCAS_OK = re.compile(r"^(cc0|public domain|pd\b|pd-|cc[- ]by(?![- ]?(nc|nd|sa)))", re.I)
RUINS = ("logo", "crest", "flag", "bandeira", "map", "mapa", "diagram", "broadcast", "tv ", "screenshot", "trophy", "poster",
         "stamp", "coin", "emblem", "badge", "caricature", "cartoon")


def _json(url, hdr=None):
    h = dict(UA); h.update(hdr or {})
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=40) as r:
        return json.load(r)


def _baixa(url, destino, hdr=None, tent=3):
    h = dict(UA); h.update(hdr or {})
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=180) as r:
                pathlib.Path(destino).write_bytes(r.read())
            return True
        except Exception as e:  # noqa: BLE001
            print(f"  download falhou ({e})"); time.sleep(4 + 6 * i)
    return False


def _limpa(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def licenca_ok(nome):
    return bool(nome) and bool(LICENCAS_OK.match(nome.strip()))


# ---------------------------------------------------------------- Wikimedia Commons
def _commons_busca(q, tipo, limite=25):
    qs = urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": limite,
        "gsrsearch": f"{q} filetype:{tipo}", "prop": "imageinfo",
        "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1600,
        "iiextmetadatafilter": "LicenseShortName|Artist|Credit|NonFree|ImageDescription|ObjectName"})
    pg = (_json(f"{COMMONS}?{qs}").get("query") or {}).get("pages", {})
    return sorted(pg.values(), key=lambda x: x.get("index", 0))


def _commons_item(p, tipo, usados):
    info = (p.get("imageinfo") or [{}])[0]
    meta = info.get("extmetadata") or {}
    g = lambda k: _limpa((meta.get(k) or {}).get("value", ""))  # noqa: E731
    titulo = p.get("title", "")
    if titulo in usados or g("NonFree").lower() in ("true", "1", "yes"):
        return None
    if not licenca_ok(g("LicenseShortName")) or any(r in (titulo + " " + g("ObjectName")).lower() for r in RUINS):
        return None
    if tipo == "video" and "own work" not in g("Credit").lower() and "obra do próprio" not in g("Credit").lower():
        return None  # vídeo só se o autor diz que é dele
    if tipo == "bitmap" and min(info.get("width", 0), info.get("height", 0)) < 900:
        return None
    return {"titulo": titulo, "url": info.get("url"), "thumb": info.get("thumburl"), "pagina": info.get("descriptionurl"),
            "autor": g("Artist")[:60] or "autor não informado", "licenca": g("LicenseShortName"), "mime": info.get("mime", "")}


def commons_foto(q, pasta, nome, cred, usados=None):
    """Foto de alta qualidade (≥900px no menor lado) para fotos/<nome>.jpg."""
    usados = usados if usados is not None else set()
    try:
        for p in _commons_busca(q, "bitmap"):
            it = _commons_item(p, "bitmap", usados)
            if not it or not (it["thumb"] or it["url"]):
                continue
            bruto = pathlib.Path(pasta) / f"{nome}_raw"
            if not _baixa(it["thumb"] or it["url"], bruto):
                continue
            from PIL import Image
            Image.open(bruto).convert("RGB").save(pathlib.Path(pasta) / f"{nome}.jpg", quality=90)
            bruto.unlink(); usados.add(it["titulo"])
            cred.append(f"- Foto {nome}: {it['autor']} · {it['licenca']} · {it['pagina']} (Wikimedia Commons)")
            return nome
    except Exception as e:  # noqa: BLE001
        print("  commons_foto falhou:", q, e)
    return None


def commons_video(q, pasta, cred, usados=None):
    """Vídeo (webm/ogv/mp4) da Commons → mp4 720p em pasta/cm<n>.mp4."""
    usados = usados if usados is not None else set()
    try:
        for p in _commons_busca(q, "video"):
            it = _commons_item(p, "video", usados)
            if not it or not it["url"]:
                continue
            ext = pathlib.PurePosixPath(urllib.parse.urlparse(it["url"]).path).suffix or ".webm"
            n = f"cm{abs(hash(it['titulo'])) % 10**7}"
            bruto = pathlib.Path(pasta) / f"{n}_raw{ext}"
            if not _baixa(it["url"], bruto):
                continue
            r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(bruto), "-t", "20", "-vf", "scale=-2:720",
                                "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(pathlib.Path(pasta) / f"{n}.mp4")])
            bruto.unlink()
            if r.returncode != 0:
                continue
            usados.add(it["titulo"])
            cred.append(f"- Clipe {n}: {it['autor']} · {it['licenca']} · {it['pagina']} (Wikimedia Commons)")
            return n
    except Exception as e:  # noqa: BLE001
        print("  commons_video falhou:", q, e)
    return None


# ---------------------------------------------------------------- Pexels (precisa de chave grátis)
def pexels_video(q, pasta, cred, usados=None):
    chave = os.environ.get("PEXELS_API_KEY", "")
    if not chave:
        return None
    usados = usados if usados is not None else set()
    try:
        d = _json("https://api.pexels.com/videos/search?" + urllib.parse.urlencode({"query": q, "per_page": 20, "orientation": "portrait"}),
                  {"Authorization": chave})
        for v in d.get("videos", []):
            if v["id"] in usados or v.get("duration", 0) < 4:
                continue
            arqs = sorted([f for f in v.get("video_files", []) if f.get("file_type") == "video/mp4" and 600 <= min(f.get("width", 0), f.get("height", 0)) <= 1100],
                          key=lambda f: -f.get("height", 0))
            if not arqs:
                continue
            n = f"pe{v['id']}"
            if _baixa(arqs[0]["link"], pathlib.Path(pasta) / f"{n}.mp4"):
                usados.add(v["id"])
                cred.append(f"- Clipe {n}: Pexels #{v['id']} ({(v.get('user') or {}).get('name', '?')}) {v.get('url')} — Licença Pexels")
                return n
    except Exception as e:  # noqa: BLE001
        print("  pexels_video falhou:", q, e)
    return None


def pexels_foto(q, pasta, nome, cred, usados=None):
    chave = os.environ.get("PEXELS_API_KEY", "")
    if not chave:
        return None
    usados = usados if usados is not None else set()
    try:
        d = _json("https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": q, "per_page": 20, "orientation": "portrait"}),
                  {"Authorization": chave})
        for f in d.get("photos", []):
            if f["id"] in usados:
                continue
            if _baixa(f["src"]["large2x"], pathlib.Path(pasta) / f"{nome}.jpg"):
                usados.add(f["id"])
                cred.append(f"- Foto {nome}: Pexels #{f['id']} ({f.get('photographer')}) {f.get('url')} — Licença Pexels")
                return nome
    except Exception as e:  # noqa: BLE001
        print("  pexels_foto falhou:", q, e)
    return None


# ---------------------------------------------------------------- Openverse (imagens CC)
def openverse_foto(q, pasta, nome, cred, usados=None):
    usados = usados if usados is not None else set()
    try:
        d = _json("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(
            {"q": q, "license": "cc0,pdm,by", "page_size": 20, "mature": "false", "category": "photograph"}))
        for f in d.get("results", []):
            if f["id"] in usados or not f.get("url") or min(f.get("width") or 0, f.get("height") or 0) < 900:
                continue
            if any(r in (f.get("title") or "").lower() for r in RUINS):
                continue
            bruto = pathlib.Path(pasta) / f"{nome}_raw"
            if not _baixa(f["url"], bruto):
                continue
            from PIL import Image
            Image.open(bruto).convert("RGB").save(pathlib.Path(pasta) / f"{nome}.jpg", quality=90)
            bruto.unlink(); usados.add(f["id"])
            cred.append(f"- Foto {nome}: {f.get('creator') or 'autor não informado'} · {f.get('license', '').upper()} {f.get('license_version', '')} · {f.get('foreign_landing_url')} (Openverse)")
            return nome
    except Exception as e:  # noqa: BLE001
        print("  openverse_foto falhou:", q, e)
    return None


def foto(fonte, q, pasta, nome, cred, usados=None):
    """Tenta a fonte pedida; se falhar, as outras, nessa ordem."""
    ordem = [fonte] + [f for f in ("commons", "openverse", "pexels") if f != fonte]
    fn = {"commons": commons_foto, "openverse": openverse_foto, "pexels": pexels_foto}
    for f in ordem:
        r = fn[f](q, pasta, nome, cred, usados)
        if r:
            return r
    return None
