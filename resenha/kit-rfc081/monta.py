#!/usr/bin/env python3
"""Short rfc080 — Real Madrid 5 x 0 Osasuna (LaLiga, 13/12/2026, jogo encerrado), golaço de Vini Jr.
Fontes (conferidas em 14/12/2026):
  - Placar 5 x 0 no Bernabéu; Mbappé (pênalti), Bernardo Silva, Güler, Vini Jr. e Espí: Metrópoles, ESPN, Brasil 247, Yahoo/OneFootball; jogo também relatado por Real Madrid (oficial) e 101 Great Goals.
  - Gol do Vini de fora da área, no ângulo: Metrópoles, ESPN, Brasil 247. Passe dele para o 5º: ESPN, Metrópoles, Brasil 247.
  - Real 2º com 40 pontos, 8 atrás do Barcelona (48): Metrópoles, ESPN, Brasil 247.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Arsenal estava seis jogos sem ganhar, e o Bruno Guimarães fez gol na volta da vitória.",
 "Foi quatro a um no Bournemouth, no domingo, no Emirates.",
 "Havertz abriu de pênalti, o Hill empatou, e o Ødegaard virou, também de pênalti.",
 "Aí o Bruno Guimarães completou o rebote do goleiro e fez o terceiro. O Ødegaard fechou.",
 "O Arsenal foi a trinta e quatro pontos e abriu seis de vantagem sobre o City."
]
CFG = {
 "id": "rfc081",
 "escudos": [
  "ars"
 ],
 "escudos_wiki": {
  "ars": "Arsenal F.C."
 },
 "quando": "2026-12-15T11:30:00-03:00",
 "retratos": {
  "bruno": {
   "materia": [
    "https://trivela.com.br/inglaterra/premier-league/bruno-guimaraes-goleada-arsenal-provoca-criticos-comemoracao/",
    "https://www.flashscore.com.br/noticias/futebol-premier-league-bruno-guimaraes-marca-arsenal-goleia-e-abre-6-pontos-na-lideranca-na-premier-league/CEOQEhfA/",
    "https://br.soccerway.com/noticias/futebol-premier-league-bruno-guimaraes-marca-arsenal-goleia-e-abre-6-pontos-na-lideranca-na-premier-league/CEOQEhfA/"
   ],
   "exigir": [
    "bruno"
   ]
  },
  "time": {
   "materia": [
    "https://www.gazetaesportiva.com/times/arsenal/arsenal-goleia-bournemouth-dois-gols-odegaard/",
    "https://abcdoabc.com.br/arsenal-goleia-bournemouth-vantagem-ingles/"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "pen": {
   "materia": [
    "https://www.flashscore.com.br/noticias/futebol-premier-league-bruno-guimaraes-marca-arsenal-goleia-e-abre-6-pontos-na-lideranca-na-premier-league/CEOQEhfA/",
    "https://br.soccerway.com/noticias/futebol-premier-league-bruno-guimaraes-marca-arsenal-goleia-e-abre-6-pontos-na-lideranca-na-premier-league/CEOQEhfA/"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "gol": {
   "materia": [
    "https://www.diariodepernambuco.com.br/esportes-dp/interior/2026/12/11731432-bruno-guimaraes-marca-e-arsenal-goleia-bournemouth-pela-premier-league.html",
    "https://www.flashscore.com.br/noticias/futebol-premier-league-bruno-guimaraes-marca-arsenal-goleia-e-abre-6-pontos-na-lideranca-na-premier-league/CEOQEhfA/",
    "https://www.oliberal.com/esportes/bruno-guimaraes-marca-e-arsenal-goleia-bournemouth-pela-premier-league-1.1203979"
   ],
   "exigir": [
    "bruno"
   ]
  },
  "tab": {
   "materia": [
    "https://www.oliberal.com/esportes/bruno-guimaraes-marca-e-arsenal-goleia-bournemouth-pela-premier-league-1.1203979",
    "https://trivela.com.br/inglaterra/premier-league/bruno-guimaraes-goleada-arsenal-provoca-criticos-comemoracao/",
    "https://www.gazetaesportiva.com/times/arsenal/arsenal-goleia-bournemouth-dois-gols-odegaard/"
   ],
   "exigir": [
    "arsenal",
    "bruno"
   ]
  }
 },
 "cta": {
  "tipo": "compartilhar",
  "fala": "O Bruno merece ser titular do Arsenal? Comenta e manda pro amigo que torce pro Arsenal."
 },
 "publicar": {
  "titulo": "Bruno Guimarães marca e o Arsenal goleia o Bournemouth 😳 #arsenal #shorts",
  "descricao": "Premier League, domingo (13/12): Arsenal 4 x 1 Bournemouth no Emirates. Havertz (pênalti), Ødegaard (dois, um de pênalti) e Bruno Guimarães marcaram; Hill descontou. O Arsenal tem 34 pontos, 6 à frente do Manchester City.\n\nO Bruno merece ser titular? Comenta 👇\n\nFontes: Gazeta Esportiva, Trivela, ABC do ABC, Estadão Conteúdo (O Liberal e Diario de Pernambuco) e Flashscore.\nFotos: Trivela, Flashscore, Gazeta Esportiva (AFP), ABC do ABC, O Liberal, Diario de Pernambuco.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["bruno guimarães","arsenal","premier league","bournemouth","ødegaard","resenha fc"],
  "comentario": "O Bruno merece ser titular? 👇"
 },
 "grade": "neutro",
 "clipes": {},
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
   "impacto",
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
   "ding",
   0.55
  ],
  [
   4,
   0.06,
   "pop",
   0.45
  ],
  [
   4,
   0.7,
   "impacto",
   0.55
  ],
  [
   5,
   0.06,
   "pop",
   0.45
  ],
  [
   5,
   0.7,
   "ding",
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
