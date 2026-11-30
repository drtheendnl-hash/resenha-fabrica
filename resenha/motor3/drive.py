#!/usr/bin/env python3
"""Pasta de materiais no Google Drive (somente leitura) para o motor v3.1 — Resenha FC.

O Jonatan solta os vídeos na pasta do Drive; na hora do render o kit.py baixa só o arquivo que o kit pede, corta o trecho e usa.
Nada fica no repositório público: o arquivo existe só na máquina temporária do Actions e some no fim do job.

Segredos do repositório (Settings > Secrets and variables > Actions):
  DRIVE_SA_JSON    conteúdo do arquivo .json da conta de serviço (chave) — a conta só enxerga o que for compartilhado com ela
  DRIVE_PASTA_ID   id da pasta do Drive (o trecho final do link da pasta)
Acesso: a pasta precisa estar compartilhada, como Leitor, com o e-mail da conta de serviço (client_email do .json).
"""
import json
import os
import pathlib

ESCOPO = ["https://www.googleapis.com/auth/drive.readonly"]
API = "https://www.googleapis.com/drive/v3/files"


def _sessao():
    bruto = os.environ.get("DRIVE_SA_JSON", "").strip()
    if not bruto or not os.environ.get("DRIVE_PASTA_ID", "").strip():
        return None
    from google.auth.transport.requests import AuthorizedSession
    from google.oauth2 import service_account
    cred = service_account.Credentials.from_service_account_info(json.loads(bruto), scopes=ESCOPO)
    return AuthorizedSession(cred)


def disponivel():
    return bool(os.environ.get("DRIVE_SA_JSON", "").strip() and os.environ.get("DRIVE_PASTA_ID", "").strip())


def listar():
    """Arquivos da pasta e de todas as subpastas (ex.: "MODELOS VIDEOS MEMES"). Cada item traz id, name, mimeType, size."""
    s = _sessao()
    if not s:
        return []
    achados, fila, vistas = [], [os.environ["DRIVE_PASTA_ID"].strip()], set()
    while fila:
        pasta = fila.pop(0)
        if pasta in vistas:
            continue
        vistas.add(pasta)
        token = None
        while True:
            params = {"q": f"'{pasta}' in parents and trashed=false", "fields": "nextPageToken,files(id,name,mimeType,size)",
                      "pageSize": 200, "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"}
            if token:
                params["pageToken"] = token
            r = s.get(API, params=params, timeout=60)
            r.raise_for_status()
            d = r.json()
            for f in d.get("files", []):
                if f["mimeType"] == "application/vnd.google-apps.folder":
                    fila.append(f["id"])
                else:
                    achados.append(f)
            token = d.get("nextPageToken")
            if not token:
                break
    return achados


def _norm(s):
    import re
    import unicodedata
    s = unicodedata.normalize("NFKC", s).casefold()  # NFKC: a barra larga "｜" dos títulos do YouTube vira "|"
    s = re.sub(r"\.(mp4|webm|mov|mkv|m4v|mp3|m4a|wav)$", "", s.strip())
    return " ".join(s.split())


def _acha(arquivos, nome):
    """Acha o arquivo pelo nome: igual, ou começando com o texto pedido, ou contendo o texto (sem maiúsculas, sem extensão)."""
    q = _norm(nome)
    for teste in (lambda n: n == q, lambda n: n.startswith(q), lambda n: q in n):
        for f in arquivos:
            if teste(_norm(f["name"])):
                return f
    return None


def baixa(nome, destino):
    """Baixa o arquivo da pasta. 'nome' pode ser o nome completo ou só o começo/um trecho dele (ex.: "FESTA DO TETRA"). Devolve o Path ou None."""
    s = _sessao()
    if not s:
        return None
    achado = _acha(listar(), nome)
    if not achado:
        print(f"  Drive: '{nome}' não está na pasta. Arquivos lá:", [f["name"] for f in listar()][:20])
        return None
    destino = pathlib.Path(destino)
    with s.get(f"{API}/{achado['id']}", params={"alt": "media", "supportsAllDrives": "true"}, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(destino, "wb") as fh:
            for bloco in r.iter_content(1 << 20):
                fh.write(bloco)
    print(f"  Drive: baixado '{achado['name']}' ({destino.stat().st_size // 1024} KB)")
    return destino
