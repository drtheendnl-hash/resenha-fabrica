#!/usr/bin/env python3
"""Short rfc103 — Prévia do Boxing Day da Premier League (sábado 26/12/2026), formato "rodada em gráfico". Edição raiz, trilha tensa.
Fontes (conferidas em 25/12/2026, madrugada; as cinco páginas dão os MESMOS sete jogos e horários de Brasília, sem divergência):
  - O Tempo 24/12 12h (https://www.otempo.com.br/sports/futebol-internacional/2026/12/24/boxing-day-2026-na-premier-league-veja-jogos-horarios-e-destaques-da-rodada)
  - Super Rádio Tupi 24/12 10h22 (https://www.tupi.fm/esportes/futebol-internacional/boxing-day-2026-premier-league-jogos-horarios/)
  - Metrópoles 24/12 07h42 (https://www.metropoles.com/esportes/premier-league-confira-os-jogos-da-tradicional-rodada-de-boxing-day)
  - Real News 24/12 (https://realnews.com.br/boxing-day-2026-premier-league-jogos-horarios/)
  - GuaíraNews 24/12 10h02 (https://www.guairanews.com/2026/12/24/boxing-day-premier-league-jogos-26-27-dezembro-2026-onde-assistir/)
  Jogos (26/12): 9h30 Aston Villa x Leeds; 12h Ipswich x Brentford, Everton x Sunderland, Tottenham x Bournemouth, Fulham x Brighton; 14h30 Hull City x Liverpool; 17h Newcastle x Manchester City.
  Observação ao revisor: o Metrópoles inverte o mandante do último jogo no corpo do texto (lista dá Newcastle x City, igual às demais). NÃO usados: canais (só O Tempo informa), posição na tabela, rodada do domingo.
  Imagens: as og:image dessas páginas não servem (foto de outro jogo, jogador sem relação, arte de outra partida); por isso o vídeo é gráfico (escudos + clipes de banco), como o rfc097. Sem foto de pessoa.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Amanhã tem Boxing Day na Premier League, com sete jogos num dia só. Qual você não perde?",
 "O dia abre às nove e meia, com Aston Villa e Leeds. Ao meio-dia entram Ipswich e Brentford, e Everton e Sunderland.",
 "Também ao meio-dia: Tottenham e Bournemouth, e Fulham e Brighton.",
 "Às duas e meia, o Hull recebe o Liverpool. E às cinco, Newcastle e Manchester City fecham a rodada. Horário de Brasília."
]
CFG = {
 "escudos": ["liv", "new"],
 "escudos_wiki": {"avl": "Aston Villa F.C.", "lee": "Leeds United F.C.", "ips": "Ipswich Town F.C.", "bre": "Brentford F.C.", "eve": "Everton F.C.",
                  "sun": "Sunderland A.F.C.", "tot": "Tottenham Hotspur F.C.", "bou": "AFC Bournemouth", "ful": "Fulham F.C.",
                  "bri": "Brighton & Hove Albion F.C.", "hul": "Hull City A.F.C.", "mci": "Manchester City F.C."},
 "quando": "2026-12-25T18:30:00-03:00",
 "retratos": {},
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "1": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]},
  "2": {"buscas": [{"q": "soccer goal net", "exigir": ["soccer", "football", "goal"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "football pitch aerial", "exigir": ["soccer", "football", "pitch", "field", "stadium"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "seguir", "fala": "Qual desses jogos você não perde? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Boxing Day amanhã: os 7 jogos e horários da Premier League ⚽ #premierleague",
  "descricao": "Boxing Day da Premier League, sábado 26/12/2026 (horário de Brasília): 9h30 Aston Villa x Leeds; 12h Ipswich x Brentford, Everton x Sunderland, Tottenham x Bournemouth e Fulham x Brighton; 14h30 Hull City x Liverpool; 17h Newcastle x Manchester City.\n\nQual jogo você não perde? Comenta 👇\n\nFontes: O Tempo, Super Rádio Tupi, Metrópoles, Real News e GuaíraNews (24/12/2026), que trazem os mesmos jogos e horários.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos (Wikipédia); clipes ilustrativos de banco.\n\n#premierleague #boxingday #futebol #shorts",
  "tags": ["premier league", "boxing day", "liverpool", "manchester city", "newcastle", "resenha fc"],
  "comentario": "Qual jogo você não perde? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc103"
}
CFG["linhas"] = LINHAS

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
