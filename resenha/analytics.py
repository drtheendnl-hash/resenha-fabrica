"""Resenha FC: métricas do canal, todo dia.

Camada 1 (sempre funciona, sem segredo): feed RSS público do canal -> views e curtidas de cada vídeo.
Camada 2 (se houver secrets): YouTube Data API (todos os vídeos, inclusive agendados e privados) +
YouTube Analytics API (retenção: % assistido, duração média, inscritos ganhos, origem do tráfego).

Grava:
  resenha/metricas/ultimo.json   estatísticas por vídeo (+ histórico diário em resenha/metricas/AAAA-MM-DD.json)
  resenha/relatorios/analytics.json e analytics.md   (só se a Analytics API responder)

PRIVACIDADE: este repositório é PÚBLICO. Por isso o relatório NÃO grava receita, país, idade/gênero do público nem
qualquer dado de pessoa. Só números de vídeo e de canal que o próprio YouTube já mostra ou que não identificam ninguém.
Somente leitura: não altera nada no canal.
Secrets (opcionais): ANALYTICS_YT_* (cliente com escopo yt-analytics.readonly) ou RFC_YT_* como reserva.
"""
import datetime as dt, json, os, pathlib, sys, urllib.request
import xml.etree.ElementTree as ET

RAIZ = pathlib.Path(__file__).resolve().parents[1]
CANAL = "UClDwf_FdHU0G3lKan-9rZsA"  # @resenhafc-x4i
DIAS = int(os.environ.get("ANALYTICS_DIAS", "28"))
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}


def rss():
    """Camada 1: os 15 vídeos mais recentes, números públicos."""
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CANAL}"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ResenhaFC-metricas/1.0"}), timeout=40) as r:
        raiz = ET.fromstring(r.read())
    saida = {}
    for e in raiz.findall("a:entry", NS):
        s = e.find("m:group/m:community/m:statistics", NS)
        l = e.find("m:group/m:community/m:starRating", NS)
        vid = e.find("yt:videoId", NS).text
        saida[vid] = {"titulo": e.find("a:title", NS).text, "publicado": e.find("a:published", NS).text,
                      "views_total": int(s.get("views")) if s is not None else None,
                      "likes_total": int(l.get("count")) if l is not None else None, "fonte": "rss"}
    return saida


def cred():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    cid = (os.environ.get("ANALYTICS_YT_CLIENT_ID") or os.environ.get("RFC_YT_CLIENT_ID") or "").strip()
    sec = (os.environ.get("ANALYTICS_YT_CLIENT_SECRET") or os.environ.get("RFC_YT_CLIENT_SECRET") or "").strip()
    tok = (os.environ.get("ANALYTICS_YT_REFRESH_TOKEN") or os.environ.get("RFC_YT_REFRESH_TOKEN") or "").strip()
    if not (cid and sec and tok):
        return None
    c = Credentials(None, refresh_token=tok, client_id=cid, client_secret=sec, token_uri="https://oauth2.googleapis.com/token")
    c.refresh(Request())
    return c


def tabela(resp):
    cols = [h["name"] for h in resp.get("columnHeaders", [])]
    return [dict(zip(cols, linha)) for linha in resp.get("rows", [])]


def consulta(ya, nome, avisos, **kw):
    try:
        return tabela(ya.reports().query(ids="channel==MINE", **kw).execute())
    except Exception as e:  # um grupo indisponível não derruba o resto
        avisos.append(f"{nome}: {type(e).__name__}: {str(e)[:160]}")
        print(f"::warning::{nome} indisponível ({type(e).__name__})")
        return None


def main():
    hoje = dt.date.today()
    agora = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    avisos = []
    videos = rss()
    nivel = "rss"
    canal_info = {}
    rel = None

    try:
        c = cred()
    except Exception as e:
        c = None
        avisos.append(f"credencial: {type(e).__name__}: {str(e)[:160]}")
    if c:
        try:
            from googleapiclient.discovery import build
            yt = build("youtube", "v3", credentials=c)
            ya = build("youtubeAnalytics", "v2", credentials=c)
            ch = yt.channels().list(part="id,snippet,statistics,contentDetails", mine=True).execute()["items"][0]
            if ch["id"] != CANAL:
                sys.exit(f"Token é do canal {ch['id']}, não do Resenha FC ({CANAL}). Nada gravado.")
            canal_info = {"titulo": ch["snippet"]["title"], "inscritos": ch["statistics"].get("subscriberCount"),
                          "views_total": ch["statistics"].get("viewCount"), "videos": ch["statistics"].get("videoCount")}
            up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
            ids, tok = [], None
            while True:
                r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
                ids += [i["contentDetails"]["videoId"] for i in r["items"]]
                tok = r.get("nextPageToken")
                if not tok:
                    break
            for i in range(0, len(ids), 50):
                for v in yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i + 50])).execute()["items"]:
                    videos[v["id"]] = {"titulo": v["snippet"]["title"], "publicado": v["snippet"]["publishedAt"],
                                       "privacidade": v["status"]["privacyStatus"], "duracao": v["contentDetails"]["duration"],
                                       "views_total": int(v["statistics"].get("viewCount", 0)),
                                       "likes_total": int(v["statistics"].get("likeCount", 0)),
                                       "comentarios_total": int(v["statistics"].get("commentCount", 0)), "fonte": "data_api"}
            nivel = "data_api"
            fim = hoje - dt.timedelta(days=1)
            ini = fim - dt.timedelta(days=DIAS - 1)
            per = dict(startDate=ini.isoformat(), endDate=fim.isoformat())
            base = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained,subscribersLost"
            rel = {"gerado_em": agora, "periodo": per, "canal": canal_info,
                   "por_dia": consulta(ya, "por_dia", avisos, metrics=base, dimensions="day", sort="day", **per),
                   "total": consulta(ya, "total", avisos, metrics=base, **per),
                   "por_video": consulta(ya, "por_video", avisos, metrics=base, dimensions="video", sort="-views", maxResults=50, **per),
                   "origem_trafego": consulta(ya, "origem_trafego", avisos, metrics="views,estimatedMinutesWatched",
                                              dimensions="insightTrafficSourceType", sort="-views", **per),
                   "avisos": avisos}
            for v in rel["por_video"] or []:
                v["titulo"] = videos.get(v.get("video"), {}).get("titulo")
                if v.get("video") in videos:
                    videos[v["video"]]["analytics_28d"] = {k: v.get(k) for k in
                        ("views", "estimatedMinutesWatched", "averageViewDuration", "averageViewPercentage", "subscribersGained", "likes", "comments", "shares")}
            if rel["por_video"] is not None or rel["total"] is not None:
                nivel = "analytics"
        except SystemExit:
            raise
        except Exception as e:
            avisos.append(f"api: {type(e).__name__}: {str(e)[:200]}")
            print(f"::warning::API indisponível, ficando só com o RSS ({type(e).__name__})")

    pm = RAIZ / "resenha" / "metricas"
    pm.mkdir(parents=True, exist_ok=True)
    dados = {"gerado_em": agora, "nivel": nivel, "canal": canal_info or {"id": CANAL}, "avisos": avisos, "videos": videos}
    txt = json.dumps(dados, ensure_ascii=False, indent=1) + "\n"
    (pm / "ultimo.json").write_text(txt, encoding="utf-8")
    (pm / f"{hoje.isoformat()}.json").write_text(txt, encoding="utf-8")
    print(f"Métricas gravadas: {len(videos)} vídeos, nível {nivel}")

    if rel:
        pr = RAIZ / "resenha" / "relatorios"
        pr.mkdir(parents=True, exist_ok=True)
        (pr / "analytics.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        t = (rel["total"] or [{}])[0]
        md = [f"# Analytics Resenha FC — {rel['periodo']['startDate']} a {rel['periodo']['endDate']}", "",
              f"Gerado em {agora}. {canal_info.get('inscritos')} inscritos, {canal_info.get('videos')} vídeos.", "",
              "## Resumo do período", "",
              f"- Visualizações: {t.get('views', 'n/d')}", f"- Minutos assistidos: {t.get('estimatedMinutesWatched', 'n/d')}",
              f"- Duração média de visualização (s): {t.get('averageViewDuration', 'n/d')}",
              f"- Percentual médio assistido: {t.get('averageViewPercentage', 'n/d')}",
              f"- Inscritos ganhos / perdidos: {t.get('subscribersGained', 'n/d')} / {t.get('subscribersLost', 'n/d')}",
              f"- Curtidas / comentários / compartilhamentos: {t.get('likes', 'n/d')} / {t.get('comments', 'n/d')} / {t.get('shares', 'n/d')}", "",
              "## Vídeos por visualizações", "", "| Vídeo | Views | % assistido | Duração média (s) | Inscritos ganhos |", "|---|---|---|---|---|"]
        for v in (rel["por_video"] or [])[:25]:
            md.append(f"| {(v.get('titulo') or v.get('video') or '')[:70]} | {v.get('views')} | {v.get('averageViewPercentage')} | {v.get('averageViewDuration')} | {v.get('subscribersGained')} |")
        md += ["", "## Origem do tráfego", ""] + [f"- {o.get('insightTrafficSourceType')}: {o.get('views')} views" for o in rel["origem_trafego"] or []]
        if avisos:
            md += ["", "## Avisos", ""] + [f"- {a}" for a in avisos]
        (pr / "analytics.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        print("Relatório gravado em resenha/relatorios/analytics.md")


if __name__ == "__main__":
    main()
