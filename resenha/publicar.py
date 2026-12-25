"""Resenha FC: envia um Short pronto ao canal pela YouTube Data API e (opcional) comenta.
Lê resenha/publicar/<id>.json:
  {"id": "rfc025", "video": "resenha/publicar/rfc025.mp4", "titulo": "...", "descricao": "...",
   "tags": [...], "quando": "agora" | "2026-11-20T11:30:00-03:00", "comentario": "...", "status": "pronto"}
Vídeo longo (deitado): "tipo": "longo", "partes": ["resenha/publicar/x.mp4.00", ...], "capa": "resenha/publicar/x-capa.jpg" no lugar de
"video"; o arquivo vem cortado em pedaços de menos de 100 MB (limite do GitHub) e é remontado aqui, o título vai sem #shorts e a capa vai junto.
Só envia status "pronto"; ao terminar grava status "publicado"/"agendado" e youtube_id no mesmo JSON.
Secrets: RFC_YT_CLIENT_ID, RFC_YT_CLIENT_SECRET, RFC_YT_REFRESH_TOKEN (conta do canal Resenha FC,
escopos youtube.force-ssl e yt-analytics.readonly)."""
import datetime as dt, hashlib, json, os, pathlib, sys
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPERADO = "UClDwf_FdHU0G3lKan-9rZsA"  # @resenhafc-x4i — trava contra publicar no canal errado

def cred():
    c = Credentials(None, refresh_token=os.environ["RFC_YT_REFRESH_TOKEN"].strip(),
                    client_id=os.environ["RFC_YT_CLIENT_ID"].strip(), client_secret=os.environ["RFC_YT_CLIENT_SECRET"].strip(),
                    token_uri="https://oauth2.googleapis.com/token")
    c.refresh(Request()); return c

def poe_capa(yt, vid, capa):
    try:
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(capa))).execute(); print("capa definida:", vid); return True
    except Exception as e:  # canal sem telefone validado não aceita capa própria (youtube.com/verify); o vídeo continua no ar
        print(f"::warning::capa não definida ({type(e).__name__}: {e})"); return False

def main():
    if not os.environ.get("RFC_YT_REFRESH_TOKEN"):
        print("::warning::Canal Resenha FC não conectado (secret RFC_YT_REFRESH_TOKEN ausente)."); return
    yt = build("youtube", "v3", credentials=cred())
    canal = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    if canal != ESPERADO:
        sys.exit(f"Token é do canal {canal}, não do Resenha FC ({ESPERADO}). Nada enviado.")
    print(f"Conexão ok: canal {canal} (Resenha FC)")
    for f in sorted((RAIZ / "resenha" / "publicar").glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if r.get("youtube_id") and r.get("capa") and not r.get("capa_ok"):  # vídeo já enviado, capa ainda faltando: tenta de novo
            r["capa_ok"] = poe_capa(yt, r["youtube_id"], RAIZ / r["capa"]); f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); continue
        if r.get("status") != "pronto": continue
        longo = r.get("tipo") == "longo"; capa = None
        if longo:
            video = pathlib.Path("/tmp") / f"{r['id']}.mp4"; h = hashlib.sha256()
            with video.open("wb") as o:
                for x in r["partes"]:
                    b = (RAIZ / x).read_bytes(); o.write(b); h.update(b)
            if h.hexdigest() != r["sha256"]: sys.exit(f"{f.name}: o vídeo remontado não confere. Nada enviado.")
            capa = RAIZ / r["capa"] if r.get("capa") else None
        else:
            video = RAIZ / r["video"]
        status = {"selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}
        if r.get("quando", "agora") == "agora":
            status["privacyStatus"] = "public"
        else:
            q = dt.datetime.fromisoformat(r["quando"])
            if q.tzinfo is None: sys.exit(f"{f.name}: informe o fuso em 'quando'")
            status.update(privacyStatus="private", publishAt=q.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
        titulo = r["titulo"] if longo or "#shorts" in (r["titulo"] + r["descricao"]).lower() else r["titulo"] + " #shorts"
        corpo = {"snippet": {"title": titulo[:100], "description": r["descricao"].replace("<", "‹").replace(">", "›"),
                             "tags": r.get("tags", []), "categoryId": "17", "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
                 "status": status}
        envio = yt.videos().insert(part="snippet,status", body=corpo, media_body=MediaFileUpload(str(video), chunksize=32 * 1024 * 1024 if longo else -1, resumable=True))
        resp = None
        while resp is None: _, resp = envio.next_chunk()
        vid = resp["id"]; print(f"{r['id']}: https://youtu.be/{vid} ({status['privacyStatus']})")
        if capa: r["capa_ok"] = poe_capa(yt, vid, capa)
        if r.get("comentario"):
            try:
                yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid,
                    "topLevelComment": {"snippet": {"textOriginal": r["comentario"]}}}}).execute()
            except Exception as e:  # comentário é extra; o vídeo já está no ar
                print(f"::warning::comentário não postado ({type(e).__name__})")
        r.update(status="agendado" if "publishAt" in status else "publicado", youtube_id=vid,
                 enviado_em=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
