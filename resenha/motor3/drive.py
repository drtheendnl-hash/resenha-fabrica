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
    """Nomes dos vídeos na pasta (para o log e para conferir o que o kit pede)."""
    s = _sessao()
    if not s:
        return []
    pasta = os.environ["DRIVE_PASTA_ID"].strip()
    r = s.get(API, params={"q": f"'{pasta}' in parents and trashed=false", "fields": "files(id,name,mimeType,size)",
                           "pageSize": 200, "supportsAllDrives": "true", "includeItemsFromAllDrives": "true"}, timeout=60)
    r.raise_for_status()
    return r.json().get("files", [])


def baixa(nome, destino):
    """Baixa o arquivo com esse nome (exato, sem diferenciar maiúsculas) da pasta. Devolve o Path ou None."""
    s = _sessao()
    if not s:
        return None
    achado = next((f for f in listar() if f["name"].lower() == nome.lower()), None)
    if not achado:
        print(f"  Drive: '{nome}' não está na pasta. Arquivos lá:", [f["name"] for f in listar()][:20])
        return None
    destino = pathlib.Path(destino)
    with s.get(f"{API}/{achado['id']}", params={"alt": "media", "supportsAllDrives": "true"}, stream=True, timeout=600) as r:
        r.raise_for_status()
        with open(destino, "wb") as fh:
            for bloco in r.iter_content(1 << 20):
                fh.write(bloco)
    print(f"  Drive: baixado '{nome}' ({destino.stat().st_size // 1024} KB)")
    return destino
