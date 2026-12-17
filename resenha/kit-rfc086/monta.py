#!/usr/bin/env python3
"""Short rfc086 — Palmeiras sobe oferta por Danilo (Botafogo) para 20 milhões de euros.
Fontes (conferidas em 17/12/2026):
  - Nova oferta de 20 mi de euros (~R$ 123 mi): FogãoNET citando Estadão (https://www.fogaonet.com/noticias-do-botafogo/palmeiras-oferece-20-milhoes-botafogo-danilo-otimista/), Bolavip 16/12 20h30 (https://br.bolavip.com/palmeiras/contratacao-danilo-palmeiras), Flashscore citando O Globo (https://flashscore.pt/noticias/palmeiras-aumenta-oferta-por-danilo-depois-de-proposta-recusada-pelo-botafogo/hhvBSiIj).
  - Primeira oferta de 15 mi + jogador recusada: Bolavip 13h56 (https://br.bolavip.com/botafogo/palmeiras-danilo-botafogo-oficial), Flashscore.
  - Presidente do Botafogo falou em 25 mi para mais: Bolavip 20h30, Flashscore, Sportbuzz (https://sportbuzz.com.br/futebol/2026/12/16/palmeiras-faz-oferta-por-danilo-mas-esbarra-em-exigencia-do-botafogo/).
  - Resposta pendente na noite de 16/12; prazo até o fim de semana: FogãoNET, Bolavip.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Palmeiras subiu a proposta pra ter o Danilo de volta: vinte milhões de euros.",
 "Dá uns cento e vinte e três milhões de reais pelo volante do Botafogo.",
 "A primeira oferta, de quinze milhões mais um jogador, foi recusada.",
 "E o presidente do Botafogo já falou em vinte e cinco milhões pra cima.",
 "Até quarta à noite não tinha resposta, e o Palmeiras quer resolver nesta semana."
]
CFG = {
 "id": "rfc086",
 "escudos": [
  "pal"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-17T11:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://br.bolavip.com/palmeiras/contratacao-danilo-palmeiras"
   ],
   "exigir": [
    "danilo"
   ]
  },
  "b": {
   "materia": [
    "https://sportbuzz.com.br/futebol/2026/12/16/palmeiras-faz-oferta-por-danilo-mas-esbarra-em-exigencia-do-botafogo/",
    "https://portaldopalestra.com.br/palmeiras-proposta-danilo-botafogo-reduz-pedida-20-milhoes-euros-2027/"
   ],
   "exigir": [
    "danilo"
   ]
  },
  "c": {
   "materia": [
    "https://www.fogaonet.com/noticias-do-botafogo/palmeiras-oferece-20-milhoes-botafogo-danilo-otimista/",
    "https://sports.sbt.com.br/noticia/palmeiras/palmeiras-prepara-oferta-milionaria-por-danilo-do-botafogo"
   ],
   "exigir": [
    "danilo"
   ]
  },
  "d": {
   "materia": [
    "https://br.bolavip.com/botafogo/palmeiras-danilo-botafogo-oficial"
   ],
   "exigir": [
    "danilo"
   ]
  },
  "e": {
   "materia": [
    "https://flashscore.pt/noticias/palmeiras-aumenta-oferta-por-danilo-depois-de-proposta-recusada-pelo-botafogo/hhvBSiIj"
   ],
   "exigir": [
    "danilo"
   ]
  },
  "f": {
   "materia": [
    "https://www.brasileirao.com.br/palmeiras-proposta-botafogo-danilo"
   ],
   "exigir": [
    "danilo"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Vale pagar tudo isso pelo Danilo? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Palmeiras sobe a oferta por Danilo: 20 milhões de euros 💰 #palmeiras",
  "descricao": "O Palmeiras subiu a proposta por Danilo, do Botafogo, para 20 milhões de euros (cerca de R$ 123 milhões), segundo Estadão e O Globo. A primeira, de 15 milhões mais um jogador, foi recusada. Até a noite de 16/12 não havia resposta sobre a nova oferta.\n\nVale pagar isso pelo Danilo? Comenta 👇\n\nFontes: FogãoNET, Bolavip, Flashscore e Sportbuzz.\nFotos: Bolavip, Sportbuzz, FogãoNET, Flashscore e Brasileirão.com.br (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.\n\n#palmeiras #botafogo #shorts",
  "tags": [
   "palmeiras",
   "danilo",
   "botafogo",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Danilo vale 20 milhões de euros? 👇"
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
