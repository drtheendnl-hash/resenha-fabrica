#!/usr/bin/env python3
"""Short rfc094 — Alysson faz dois gols e o Aston Villa vence o Chelsea por 2 x 0 (segunda 21/12/2026, Premier League, 16ª rodada).
Fontes (conferidas em 22/12/2026):
  - ESPN Brasil 21/12 (https://www.espn.com.br/futebol/premier-league/artigo/_/id/17666444/aston-villa-vence-chelsea-na-premier-league-com-brilho-alysson-ofusca-estevao); Gazeta Esportiva 21/12 (https://www.gazetaesportiva.com/campeonatos/premier-league/aston-villa-vence-chelsea-com-dois-gols-de-alysson-na-premier-league/); CNN Brasil 21/12 (https://www.cnnbrasil.com.br/esportes/futebol/futebol-internacional/futebol-ingles/com-grande-atuacao-de-alysson-aston-villa-vence-chelsea-na-premier-league/); Sky Sports 21/12 (https://www.skysports.com/football/news/13623828/chelsea-0-2-aston-villa-alysson-scores-twice-but-escapes-red-card-as-joao-gomes-sent-off-for-visitors); VAVEL Brasil 21/12.
  - 0 x 2 e dois gols de Alysson no 1º tempo: ESPN, Gazeta, CNN, Sky, VAVEL.
  - Expulsão de João Gomes no 2º tempo (2º amarelo): Gazeta, CNN, Sky, VAVEL. Gol do Chelsea anulado por impedimento (João Pedro): ESPN, Gazeta, VAVEL (Sky: gols anulados).
  - Villa 7º com 25 pontos, Chelsea 10º com 23: ESPN, Gazeta, CNN, VAVEL.
  - NÃO usados (divergem ou só 1 fonte): minuto exato dos gols (9' ou 10'), sequência invicta de 12 jogos (só Sky), Estêvão, lance de Alysson que escapou do vermelho (opinião/1-2 fontes).
  - Fotos: CNN Brasil (legenda: Alysson), ESPN, Sky Sports, Gazeta Esportiva (AFP), Carta Capital. Nome só sobre foto com legenda confirmada.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Alysson fez dois gols no Chelsea. Já dá pra pensar na Seleção?",
 "Os dois gols saíram antes do intervalo, em Stamford Bridge.",
 "Depois, o Villa ficou com um a menos, com a expulsão de João Gomes, e o Chelsea teve um gol anulado.",
 "Resultado: Villa em sétimo, com vinte e cinco pontos. O Chelsea é o décimo, com vinte e três."
]
CFG = {
 "id": "rfc094",
 "escudos": [],
 "quando": "2026-12-22T11:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://www.cnnbrasil.com.br/esportes/futebol/futebol-internacional/futebol-ingles/com-grande-atuacao-de-alysson-aston-villa-vence-chelsea-na-premier-league/"
   ],
   "exigir": [
    "alysson"
   ]
  },
  "b": {
   "materia": [
    "https://www.espn.com.br/futebol/premier-league/artigo/_/id/17666444/aston-villa-vence-chelsea-na-premier-league-com-brilho-alysson-ofusca-estevao",
    "https://www.vavel.com/br/futebol-internacional/2026/12/21/inglaterra/1284857-alysson-marca-duas-vezes-aston-villa-vence-o-chelsea-com-um-a-menos-e-amplia-invencibilidade.html",
    "https://www.spacemoney.com.br/esportes/chelsea-x-aston-villa-resultado-gols-e-melhores-lances-21-12-2026/"
   ],
   "exigir": [
    "villa"
   ]
  },
  "c": {
   "materia": [
    "https://www.skysports.com/football/news/13623828/chelsea-0-2-aston-villa-alysson-scores-twice-but-escapes-red-card-as-joao-gomes-sent-off-for-visitors"
   ],
   "exigir": [
    "villa"
   ]
  },
  "d": {
   "materia": [
    "https://www.gazetaesportiva.com/campeonatos/premier-league/aston-villa-vence-chelsea-com-dois-gols-de-alysson-na-premier-league/",
    "https://www.brasileirao.com.br/chelsea-aston-villa-resultado-gols",
    "https://www.spacemoney.com.br/esportes/chelsea-x-aston-villa-resultado-gols-e-melhores-lances-21-12-2026/"
   ],
   "exigir": [
    "villa"
   ]
  },
  "f": {
   "materia": [
    "https://www.cartacapital.com.br/esporte/alysson-brilha-em-stamford-bridge-e-garante-vitoria-do-aston-villa-sobre-o-chelsea/"
   ],
   "exigir": [
    "alysson"
   ]
  }
 },
 "clipes": {"1": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball goal net", "exigir": ["ball", "goal", "soccer", "football"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}},
 "cta": {
  "tipo": "todos",
  "fala": "Alysson merece a Seleção? Comenta aí e segue o Resenha."
 },
 "publicar": {
  "titulo": "Alysson faz 2 e o Aston Villa vence o Chelsea 🔥 #alysson",
  "descricao": "Alysson marcou os dois gols do Aston Villa na vitória por 2 x 0 sobre o Chelsea, em Stamford Bridge, na segunda (21/12), pela Premier League. Os dois saíram no primeiro tempo. No segundo, João Gomes foi expulso, e o Chelsea teve gol anulado por impedimento. O Villa chegou a 25 pontos, em 7º; o Chelsea é o 10º, com 23.\n\nAlysson merece uma chance na Seleção? Comenta 👇\n\nFontes: ESPN Brasil, Gazeta Esportiva, CNN Brasil, Sky Sports e VAVEL Brasil.\nFotos: CNN Brasil, ESPN, Sky Sports, Gazeta Esportiva (AFP) e Carta Capital (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#alysson #astonvilla #chelsea #premierleague #shorts",
  "tags": [
   "alysson",
   "aston villa",
   "chelsea",
   "premier league",
   "resenha fc"
  ],
  "comentario": "Alysson merece uma chance na Seleção? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [
  [
   0,
   0.02,
   "impacto",
   0.6
  ],
  [
   0,
   0.4,
   "pop",
   0.5
  ],
  [
   0,
   1.2,
   "coracao",
   0.55
  ],
  [
   1,
   0.06,
   "pop",
   0.45
  ],
  [
   1,
   0.7,
   "ding",
   0.55
  ],
  [
   2,
   0.06,
   "pop",
   0.45
  ],
  [
   2,
   0.7,
   "ooh",
   0.55
  ],
  [
   3,
   0.06,
   "pop",
   0.45
  ],
  [
   3,
   0.7,
   "impacto",
   0.55
  ]
 ]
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
