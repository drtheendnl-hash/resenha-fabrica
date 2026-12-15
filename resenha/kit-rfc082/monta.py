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
 "O time que eliminou o Palmeiras pode fazer história amanhã contra o PSG.",
 "A final da Intercontinental é amanhã, quarta, à uma da tarde de Brasília, no Catar.",
 "O Mamelodi Sundowns passou pelo Palmeiras nos pênaltis, e o goleiro Ronwen Williams defendeu duas cobranças.",
 "É o primeiro time africano numa final de torneio de clubes da FIFA desde o Raja Casablanca, em dois mil e treze.",
 "Do outro lado, o PSG é o atual campeão e quer o bi, depois de vencer o Flamengo nos pênaltis em dois mil e vinte e cinco."
]
CFG = {
 "id": "rfc082",
 "escudos": ["psg", "mam"],
 "escudos_wiki": {"mam": "Mamelodi Sundowns F.C.", "psg": "Paris Saint-Germain F.C."},
 "quando": "2026-12-15T20:45:00-03:00",
 "retratos": {
  "sund": {
   "materia": [
    "https://www.thescore.com/news/3682209/sundowns-beat-palmeiras-will-face-psg-in-intercontinental-cup-final",
    "https://kuwaittimes.com/article/55480/sports/football/mamelodi-sundowns-set-up-psg-clash-in-intercontinental-cup-final/"
   ],
   "exigir": [
    "sundowns"
   ]
  },
  "final": {
   "materia": [
    "https://www.psg.fr/en/content/paris-saint-germain-to-face-mamelodi-sundowns-in-intercontinental-cup-final",
    "https://www.sortiraparis.com/en/what-to-do-in-paris/psg/articles/360294-psg-will-face-mamelodi-sundowns-in-the-2026-intercontinental-cup-final",
    "https://www.aljazeera.com/sports/2026/12/13/mamelodi-sundowns-vs-psg-all-to-know-about-the-intercontinental-cup-final"
   ],
   "exigir": [
    "paris saint-germain",
    "psg",
    "sundowns"
   ]
  },
  "pen": {
   "materia": [
    "https://www.aljazeera.com/sports/2026/12/13/mamelodi-sundowns-vs-psg-all-to-know-about-the-intercontinental-cup-final",
    "https://kuwaittimes.com/article/55480/sports/football/mamelodi-sundowns-set-up-psg-clash-in-intercontinental-cup-final/",
    "https://www.thescore.com/news/3682209/sundowns-beat-palmeiras-will-face-psg-in-intercontinental-cup-final"
   ],
   "exigir": [
    "sundowns"
   ]
  },
  "hist": {
   "materia": [
    "https://www.enca.com/sport/mamelodi-sundowns-set-psg-clash-intercontinental-cup-final",
    "https://kuwaittimes.com/article/55480/sports/football/mamelodi-sundowns-set-up-psg-clash-in-intercontinental-cup-final/",
    "https://www.aljazeera.com/sports/2026/12/13/mamelodi-sundowns-vs-psg-all-to-know-about-the-intercontinental-cup-final"
   ],
   "exigir": [
    "sundowns"
   ]
  },
  "psg": {
   "materia": [
    "https://www.afrik-foot.com/en-za/who-are-psg-sundowns-intercontinental-cup-final-opponents",
    "https://fr.hespress.com/500204-le-psg-face-a-mamelodi-sundowns-pour-conserver-sa-couronne-intercontinentale.html",
    "https://www.psg.fr/content/le-psg-affrontera-les-mamelodi-sundowns-en-finale-de-la-coupe-intercontinentale-psg-fifa-coupe-intercontinentale-2026-2027",
    "https://www.nmas.com.mx/deportes/psg-vs-mamelodi-sundowns-cuando-se-juega-la-final-de-la-copa-intercontinentalfifa-2026/",
    "https://www.sortiraparis.com/en/what-to-do-in-paris/psg/articles/360294-psg-will-face-mamelodi-sundowns-in-the-2026-intercontinental-cup-final"
   ],
   "q": "Paris Saint-Germain Luis Enrique team celebrating",
   "exigir": [
    "paris saint-germain",
    "psg"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "Quem leva o título mundial? Deixa seu palpite nos comentários e segue o canal."
 },
 "publicar": {
  "titulo": "Quem eliminou o Palmeiras encara o PSG amanhã 😬 #psg #shorts",
  "descricao": "Copa Intercontinental: PSG x Mamelodi Sundowns, quarta (16/12), 13h de Brasília, no Estádio Ahmad Bin Ali, em Al Rayyan, no Catar. O Sundowns eliminou o Palmeiras nos pênaltis (5 x 4, após 0 x 0) e é o primeiro time africano numa final de torneio de clubes da FIFA desde o Raja Casablanca, em 2013. O PSG é o atual campeão: venceu o Flamengo nos pênaltis em 2025.\n\nQuem leva? Deixa seu palpite 👇\n\nFontes: Al Jazeera, theScore, eNCA, Kuwait Times, PSG (site oficial), Tribuna de Jundiaí e ABC do ABC.\nFotos: theScore (Getty/FIFA), Kuwait Times (AFP), PSG, Al Jazeera (AFP), eNCA (AFP), Afrik-Foot (Icon Sport).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["psg","mamelodi sundowns","copa intercontinental","palmeiras","flamengo","resenha fc"],
  "comentario": "Quem leva o título mundial? 👇"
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
