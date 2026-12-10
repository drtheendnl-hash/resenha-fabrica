#!/usr/bin/env python3
"""Short rfc068 — Flamengo sem técnico para 2027 (10/12/2026).
Fontes (09 e 10/12/2026; duas ou mais concordam):
  - Flamengo campeão brasileiro de 2026: CBF, Flashscore (21/11), Diário do Rio.
  - Jardine não fechou; Flamengo ofereceu 1 ano, Orlando City 3: TV Sim, VAVEL, Super Rádio Tupi, Goal. (Orlando ainda sem anúncio oficial: 'a caminho'.)
  - Flamengo sondou Guanaes, que está encaminhado com o São Paulo: Super Rádio Tupi, NETFLA/Itatiaia; São Paulo: CNN, VAVEL, DGABC.
  - Leonardo Jardim saiu: Super Rádio Tupi, VAVEL. Nomes: Rogério Ceni (VAVEL, Lance!, Sim Notícias; Ceni negou contato: Placar e O Tempo 29/11, TV Sim 09/12) e Rui Borges (Lance!, Terra, Tupi: oferecido, sem negociação).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "id": "rfc068",
 "linhas": [
  "O campeão brasileiro está sem técnico, e acabou de levar um não.",
  "André Jardine não fechou. O Flamengo ofereceu um ano de contrato, o Orlando City ofereceu três, e ele está a caminho dos Estados Unidos.",
  "O clube também sondou Rafael Guanaes, mas ele está encaminhado com o São Paulo.",
  "Rogério Ceni, que já negou contato, e o português Rui Borges, ex-Sporting, são citados. Por enquanto, nada fechado."
 ],
 "escudos": [
  "fla",
  "sao"
 ],
 "quando": "2026-12-10T11:30:00-03:00",
 "retratos": {
  "ceni": {"materia": ["https://placar.com.br/brasileirao/rogerio-ceni-nega-contato-com-flamengo-e-foca-no-bahia/"], "exigir": ["ceni"]},
  "taca": {
   "materia": [
    "https://www.flashscore.com.br/noticias/bicampeao-flamengo-empata-com-palmeiras-e-conquista-brasileirao/nXCSMb9e/",
    "https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/flamengo-conquista-brasileirao-2026"
   ],
   "exigir": [
    "flamengo"
   ]
  },
  "jardine": {
   "materia": [
    "https://br.bolavip.com/flamengo/postura-do-flamengo-afasta-jardine-de-acordo-e-aproxima-tecnico-do-orlando-city",
    "https://www.goal.com/br/not%C3%ADcias/flamengo-perde-forca-disputa-jardine-encaminha-acerto-clube-estados-unidos/blt43cbafa760320ec5"
   ],
   "exigir": [
    "jardine"
   ]
  },
  "guanaes": {
   "materia": [
    "https://www.cnnbrasil.com.br/esportes/futebol/sao-paulo/sao-paulo-avanca-para-ter-rafael-guanaes-como-tecnico-em-2027/",
    "https://dgabc.com.br/Noticia/4373324/sao-paulo-encaminha-contratacao-de-tecnico-para-2027"
   ],
   "exigir": [
    "guanaes",
    "são paulo"
   ]
  },
  "borges": {
   "materia": [
    "https://www.flashscore.pt/noticias/futebol-serie-a-rui-borges-apontado-ao-comando-tecnico-do-flamengo/tGeL1YD4/",
    "https://www.ojogo.pt/internacional/artigo/no-brasil-apontam-rui-borges-ao-comando-tecnico-do-flamengo/18157109"
   ],
   "exigir": [
    "rui borges"
   ]
  },
  "mesa": {
   "materia": [
    "https://www.tupi.fm/esportes/flamengo/flamengo-perde-jardine-guanaes-sem-tecnico-2027/"
   ],
   "exigir": [
    "flamengo"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "seguir",
  "fala": "Quem você quer no comando do Mengão? Comenta o nome e segue o canal."
 },
 "publicar": {
  "titulo": "Flamengo campeão está SEM técnico 😳 #flamengo",
  "descricao": "O Flamengo, campeão brasileiro de 2026, segue sem técnico para 2027. André Jardine não chegou a um acordo (o clube ofereceu um ano; o Orlando City, três). Rafael Guanaes está encaminhado com o São Paulo, e nomes como Rogério Ceni e Rui Borges aparecem, sem acerto até a gravação (10/12).\n\nQuem você quer no comando do Flamengo? Comenta 👇\n\nFontes: TV Sim Brasil, VAVEL, Super Rádio Tupi, Goal, Lance!, Terra, NETFLA, Placar, Flashscore e CBF (21/11 a 10/12/2026).\nFotos: Flashscore, Bolavip, CNN Brasil, Placar e Super Rádio Tupi (uso editorial).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "flamengo",
   "andré jardine",
   "técnico do flamengo",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Quem você quer no comando do Flamengo? 👇"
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
