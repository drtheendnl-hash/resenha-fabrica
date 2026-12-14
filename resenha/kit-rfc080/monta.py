#!/usr/bin/env python3
"""Short rfc080 — Real Madrid 5 x 0 Osasuna (LaLiga, 13/12/2026, jogo encerrado), golaço de Vini Jr.
Fontes (conferidas em 14/12/2026):
  - Placar 5 x 0 no Bernabéu; Mbappé (pênalti), Bernardo Silva, Güler, Vini Jr. e Espí: Metrópoles, ESPN, Brasil 247, Yahoo/OneFootball.
  - Gol do Vini de fora da área, no ângulo: Metrópoles, ESPN, Brasil 247. Passe dele para o 5º: ESPN, Metrópoles, Brasil 247.
  - Real 2º com 40 pontos, 8 atrás do Barcelona (48): Metrópoles, ESPN, Brasil 247.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Vini Júnior meteu um golaço e o Real Madrid atropelou o Osasuna.",
 "Foi cinco a zero no Santiago Bernabéu, neste domingo.",
 "Mbappé abriu de pênalti, e Bernardo Silva e Güler também marcaram.",
 "O Vini fez o quarto de fora da área, no ângulo, e ainda deu o passe pro quinto, do Espí.",
 "O Real chegou a quarenta pontos, mas o Barcelona segue oito na frente."
]
CFG = {
 "id": "rfc080",
 "escudos": [
  "rma"
 ],
 "escudos_wiki": {
  "rma": "Real Madrid Club de Fútbol"
 },
 "quando": "2026-12-14T19:30:00-03:00",
 "retratos": {
  "vini": {
   "materia": [
    "https://www.flashscore.com.br/noticias/real-madrid-atropela-osasuna-com-golaco-de-vini-jr-e-se-mantem-na-caca-ao-barcelona/04GyUg2E/",
    "https://sports.yahoo.com/soccer/articles/vini-jr-scores-stunner-real-220900989.html",
    "https://www.brasil247.com/esporte/real-madrid-goleia-osasuna-por-5-a-0-e-segue-na-vice-lideranca-do-espanhol/"
   ],
   "exigir": [
    "vini",
    "vinícius"
   ]
  },
  "festa": {
   "materia": [
    "https://www.espn.com.br/futebol/laliga/artigo/_/id/17637623/real-madrid-atropela-osasuna-com-golaco-de-vini-jr-e-segue-perseguicao-ao-lider-barcelona",
    "https://www.flashscore.com.br/noticias/real-madrid-atropela-osasuna-com-golaco-de-vini-jr-e-se-mantem-na-caca-ao-barcelona/04GyUg2E/"
   ],
   "exigir": [
    "vini",
    "vinícius"
   ]
  },
  "time": {
   "materia": [
    "https://ncnews.com.br/2026/12/13/real-madrid-goleia-osasuna-5-0-la-liga-pressiona-barca/",
    "https://www.espn.com.br/futebol/laliga/artigo/_/id/17637623/real-madrid-atropela-osasuna-com-golaco-de-vini-jr-e-segue-perseguicao-ao-lider-barcelona"
   ],
   "exigir": [
    "real madrid"
   ]
  },
  "gesto": {
   "materia": [
    "https://sports.yahoo.com/soccer/articles/vini-jr-scores-stunner-real-220900989.html",
    "https://www.flashscore.com.br/noticias/real-madrid-atropela-osasuna-com-golaco-de-vini-jr-e-se-mantem-na-caca-ao-barcelona/04GyUg2E/"
   ],
   "exigir": [
    "vini",
    "vinícius"
   ]
  },
  "aceno": {
   "materia": [
    "https://www.brasil247.com/esporte/real-madrid-goleia-osasuna-por-5-a-0-e-segue-na-vice-lideranca-do-espanhol/",
    "https://sports.yahoo.com/soccer/articles/vini-jr-scores-stunner-real-220900989.html"
   ],
   "exigir": [
    "vini",
    "vinícius"
   ]
  }
 },
 "cta": {
  "tipo": "compartilhar",
  "fala": "Dá pra buscar o Barcelona? Comenta e manda pro amigo barcelonista."
 },
 "publicar": {
  "titulo": "Golaço de Vini Jr. e o Real mete 5 no Osasuna 😳 #realmadrid #shorts",
  "descricao": "LaLiga, domingo (13/12): Real Madrid 5 x 0 Osasuna. Mbappé (pênalti), Bernardo Silva, Arda Güler, Vini Jr. e Espí marcaram. Vini fez o quarto de fora da área e deu o passe para o quinto. O Real tem 40 pontos, 8 atrás do Barcelona.\\n\\nDá pra buscar o Barça? Comenta 👇\\n\\nFontes: ESPN, Metrópoles, Brasil 247 e Yahoo Sports.\\nFotos: Flashscore, ESPN, NC News, Yahoo Sports e Brasil 247 (imagens ilustrativas).\\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "vini jr",
   "real madrid",
   "mbappé",
   "laliga",
   "osasuna",
   "barcelona",
   "resenha fc"
  ],
  "comentario": "O Real ainda busca o Barça? 👇"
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
