#!/usr/bin/env python3
"""Short rfc069 — Arsenal 2 x 4 Real Madrid sem Vini Jr (Champions, 09/12/2026).
Fontes (09 e 10/12/2026):
  - Placar 2 x 4 e gols (Mbappé 2, Diomandé, Bellingham; Odegaard, Gyökeres), todos no 1º tempo: Terra, LBC, Jovem Pan.
  - 6 vitórias em 6, 18 pontos: Terra, LBC, Jovem Pan, Publimetro.
  - Vini não entrou: TV Sim, GE (reproduzido na Agência Razão); Terra não o lista entre as substituições.
  - Mourinho não acredita que o time seja melhor sem Vini, pediu desculpas aos que não usou e confirmou Vini no domingo: realmadrid.com, FutbolFantasy, TV Sim.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "id": "rfc069",
 "linhas": [
  "O Real Madrid meteu quatro no Arsenal, em Londres, e o Vini Júnior não jogou nem um minuto.",
  "Mbappé fez dois, Diomandé e Bellingham completaram. Quatro a dois, com todos os gols no primeiro tempo.",
  "Com isso, o Real tem seis vitórias em seis jogos na Champions. Dezoito pontos, cem por cento.",
  "E sem o Vini é melhor? Mourinho disse que não acredita nisso, pediu desculpas a quem ficou no banco e garantiu o brasileiro no domingo."
 ],
 "escudos": [
  "rma",
  "ars"
 ],
 "quando": "2026-12-10T19:30:00-03:00",
 "retratos": {
  "lance": {
   "materia": [
    "https://www.lbc.co.uk/article/arsenal-real-madrid-champions-league-5HjdpFR_2/"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "vini": {
   "materia": [
    "https://www.thenationalnews.com/sport/football/2026/12/09/arsenal-v-real-madrid-struggles-go-on-for-vinicius-junior-as-gunners-search-for-cutting-edge-up-front/",
    "https://www.agenciarazao.com.br/noticia/2809/esporte/mourinho-discorda-que-real-e-melhor-sem-vini-jr-explica-por-que-o-nao-usou-e-diz-sou-um-defensor.html"
   ],
   "exigir": [
    "vinicius",
    "vini"
   ]
  },
  "trio": {
   "materia": [
    "https://www.record.com.mx/historia/champions-league-2026-27-resultados-mas-destacados-de-hoy-miercoles-9-diciembre-2026-2026120922254732340"
   ],
   "exigir": [
    "champions"
   ]
  },
  "dupla": {
   "materia": [
    "https://www.terra.com.br/esportes/futebol/internacional/real-madrid-vence-arsenal-e-mantem-100-na-champions,1e61b5f7036394edbc0550ef0b0df4f82osjxuv5.html"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "mou": {
   "materia": [
    "https://www.realmadrid.com/es-ES/noticias/futbol/primer-equipo/ruedas-de-prensa/mourinho-arsenal-real-madrid-09-12-2026"
   ],
   "exigir": [
    "mourinho"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "compartilhar",
  "fala": "O Real joga melhor sem o Vini? Comenta e manda pro amigo madridista."
 },
 "publicar": {
  "titulo": "Real meteu 4 no Arsenal com Vini no BANCO 😳 #realmadrid",
  "descricao": "Champions League: Arsenal 2 x 4 Real Madrid (09/12), em Londres, sem Vini Jr. em campo. Mbappé (2), Diomandé e Bellingham marcaram. O Real tem 6 vitórias em 6 jogos (18 pontos). Mourinho disse não acreditar que o time seja melhor sem o brasileiro e confirmou Vini no domingo.\n\nPra você, o Real joga melhor sem o Vini? Comenta 👇\n\nFontes: realmadrid.com, Terra, LBC, TV Sim Brasil, Jovem Pan, Publimetro e FutbolFantasy (09 e 10/12/2026).\nFotos: LBC, The National, Record, Terra e Real Madrid (uso editorial).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "real madrid",
   "vini jr",
   "arsenal",
   "champions league",
   "mourinho",
   "resenha fc"
  ],
  "comentario": "O Real joga melhor sem o Vini? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [
  [
   0,
   0.02,
   "vineboom",
   0.5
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
   "impacto",
   0.6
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
   "impacto",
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
   "ding",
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
   "ding",
   0.55
  ]
 ]
}''')

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
