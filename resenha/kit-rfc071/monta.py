#!/usr/bin/env python3
"""Short rfc071 — Prévia de véspera: Palmeiras x Mamelodi Sundowns (11/12/2026).
Fontes (09 a 11/12/2026; duas ou mais concordam):
  - 12/12, 14h de Brasília, Doha; vencedor pega o PSG na final em 16/12 (quarta): Itatiaia, Terra, CNN Brasil, GP1, GCMais.
  - Palmeiras 2 x 1 Toluca (09/12): Placar, DGABC, Nosso Palestra.
  - Apelido 'The Brazilians', uniforme amarelo e azul: Terra, CNN Brasil, Portal do Palestra, Bolavip, 365Scores.
  - Campeão da Liga dos Campeões da África 2025/26: Terra, CNN, Bolavip, 365Scores.
  - 0 x 0 com o Fluminense no Mundial de Clubes 2025: Portal do Palestra e Bolavip.
  - Arthur Sales, atacante brasileiro, ex-Vasco e Bahia: Terra e FutVasco.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "id": "rfc071",
 "linhas": [
  "Amanhã o Palmeiras enfrenta os Brasileiros. Da África do Sul!",
  "É o apelido do Mamelodi Sundowns, o campeão africano, que joga de amarelo e azul.",
  "No Mundial do ano passado, eles seguraram o Fluminense no zero a zero.",
  "E o ataque tem um brasileiro de verdade: Arthur Sales, ex-Vasco e Bahia.",
  "Já o Verdão chega depois de bater o Toluca por dois a um.",
  "O jogo é às duas da tarde, em Doha. Quem vencer pega o PSG na final de quarta."
 ],
 "escudos": [
  "pal",
  "flu"
 ],
 "escudos_wiki": {
  "mam": "Mamelodi Sundowns F.C.",
  "psg": "Paris Saint-Germain F.C."
 },
 "quando": "2026-12-11T20:45:00-03:00",
 "retratos": {
  "time": {
   "materia": [
    "https://www.terra.com.br/esportes/futebol/copa-intercontinental/mamelodi-sundowns-tudo-que-se-sabe-sobre-o-rival-do-palmeiras-no-intercontinental-2026,6ea2771c9b3e6558d14f8f45fec18f08k3ooisya.html"
   ],
   "exigir": [
    "sundowns"
   ]
  },
  "africa": {
   "materia": [
    "https://br.bolavip.com/palmeiras/quem-e-mamelodi-sundowns-rival-palmeiras"
   ],
   "exigir": [
    "sundowns"
   ]
  },
  "tecnico": {
   "materia": [
    "https://br.bolavip.com/palmeiras/tecnico-mamelodi-duelo-palmeiras-mundial"
   ],
   "exigir": [
    "cardoso"
   ]
  },
  "sales": {
   "materia": [
    "https://www.365scores.com/pt-br/news/magazine/brasileiro-mamelodi-arthur-sales-palmeiras/"
   ],
   "exigir": [
    "arthur sales"
   ]
  },
  "treino": {
   "materia": [
    "https://www.itatiaia.com.br/esportes/futebol/futebol-internacional/copa-intercontinental/palmeiras-x-mamelodi-sundowns-data-horario-e-onde-assistir/"
   ],
   "exigir": [
    "palmeiras"
   ]
  },
  "verdao": {
   "materia": [
    "https://placar.com.br/mundial-de-clubes/palmeiras-aproveita-erro-vence-o-toluca-e-avanca-na-copa-intercontinental/",
    "https://nossopalestra.com.br/noticias/mundial-de-clubes/palmeiras-vence-toluca-conquista-derbi-das-americas-e-mira-proxima-fase-do-intercontinental"
   ],
   "exigir": [
    "palmeiras"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "O Palmeiras passa? Comenta o placar e segue o canal."
 },
 "publicar": {
  "titulo": "Palmeiras pega os \"BRASILEIROS\" da África amanhã 😳 #palmeiras",
  "descricao": "Copa Intercontinental: Palmeiras x Mamelodi Sundowns, sábado (12/12), às 14h de Brasília, em Doha. O Sundowns, apelidado de The Brazilians, é o campeão africano de 2025/26, empatou em 0 a 0 com o Fluminense no Mundial de Clubes de 2025 e tem o atacante brasileiro Arthur Sales (ex-Vasco e Bahia). O Palmeiras chega depois do 2 a 1 no Toluca. O vencedor pega o PSG na final, quarta (16/12).\n\nO Palmeiras passa? Comenta o placar 👇\n\nFontes: Terra, CNN Brasil, Itatiaia, GP1, GCMais, Bolavip, Portal do Palestra, 365Scores e FutVasco (09 a 11/12/2026).\nFotos das matérias citadas: Terra, Bolavip (Getty Images), 365Scores, Itatiaia e Placar (uso editorial; imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "palmeiras",
   "mamelodi sundowns",
   "copa intercontinental",
   "mundial",
   "psg",
   "resenha fc"
  ],
  "comentario": "Qual vai ser o placar? 👇"
 },
 "clipes": {},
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
   "impacto",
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
