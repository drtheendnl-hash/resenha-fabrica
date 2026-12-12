#!/usr/bin/env python3
"""Short rfc073 — Flamengo anuncia Joaquín Papa (11/12/2026).
Fontes (11/12/2026; duas ou mais concordam):
  - Anúncio em 11/12, uruguaio, contrato de dois anos (até o fim de 2028): Metrópoles, Band, El Universo, Rádio Clube do Pará, BioBio, Portal Anativa.
  - 40 anos: Band, Portal Anativa, Rádio Clube. 55 jogos e 75%: ABCD Jornal e Portal Anativa.
  - Campeonato, copa e supercopa do Equador em 2026: El Universo, Rádio Clube, Metrópoles.
  - Eliminado pelo Flamengo nas quartas da Libertadores 2026: Metrópoles, El Universo, BioBio.
  - Bap: "é um maluco como a gente": Portal Anativa e ABCD Jornal (Rádio Clube traz "como nós").
  - Fotos: Primicias, ABCD Jornal, El Comercio, CONMEBOL, Itatiaia.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "linhas": [
  "O Flamengo contratou o técnico que ele mesmo eliminou da Libertadores!",
  "É o uruguaio Joaquín Papa, de quarenta anos, com contrato até o fim de dois mil e vinte e oito.",
  "Neste ano, no Independiente del Valle, ele ganhou o campeonato, a copa e a supercopa do Equador.",
  "Foram cinquenta e cinco jogos, com setenta e cinco por cento de aproveitamento.",
  "O presidente Bap já avisou: é um maluco como a gente."
 ],
 "escudos": [
  "fla"
 ],
 "quando": "2026-12-12T11:30:00-03:00",
 "retratos": {
  "jogo": {
   "materia": [
    "https://www.primicias.ec/deportes/futbol/envivo-flamengo-independiente-valle-copa-libertadores-cuartos-final-resultado-ver-partido-tv-132639/"
   ],
   "exigir": [
    "eliminado"
   ]
  },
  "poster": {
   "materia": [
    "https://abcdjornal.com.br/esporte/noticia/2026/12/11/flamengo-anuncia-novo-tecnico-para-a-proxima-temporada/"
   ],
   "exigir": [
    "flamengo"
   ]
  },
  "papa": {
   "materia": [
    "https://www.elcomercio.com/deportes/futbol/joaquin-papa-pulveriza-estadisticas-campeones/"
   ],
   "exigir": [
    "papa"
   ]
  },
  "titulos": {
   "materia": [
    "https://www.primicias.ec/deportes/ligapro/independiente-del-valle/independiente-valle-bicampeon-liga-pro-136686/"
   ],
   "exigir": [
    "independiente"
   ]
  },
  "banco": {
   "materia": [
    "https://gol.conmebol.com/libertadores/en/news/joaquin-papas-impressive-numbers-helm-independiente-del-valle"
   ],
   "exigir": [
    "papa"
   ]
  },
  "bap": {
   "materia": [
    "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-carioca/flamengo/bap-avalia-janela-e-revela-preco-de-camisa-9-dos-sonhos-do-flamengo/"
   ],
   "exigir": [
    "bap"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "Gostou do nome, Nação? Comenta aí e segue o canal."
 },
 "publicar": {
  "titulo": "Flamengo contrata o técnico que ele ELIMINOU 😳 #flamengo",
  "descricao": "O Flamengo anunciou em 11/12 o uruguaio Joaquín Papa, de 40 anos, como novo técnico, com contrato de dois anos (até o fim de 2028). Em 2026, pelo Independiente del Valle, ele conquistou o campeonato, a copa e a supercopa do Equador e foi eliminado pelo próprio Flamengo nas quartas da Libertadores. Foram 55 jogos, com 75% de aproveitamento.\n\nGostou do nome, Nação? Comenta 👇\n\nFontes: Metrópoles, Band, El Universo, Rádio Clube do Pará, ABCD Jornal, Portal Anativa e BioBio (11/12/2026).\nFotos: Primicias, ABCD Jornal/Flamengo, El Comercio, CONMEBOL e Itatiaia (uso editorial; imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "flamengo",
   "joaquín papa",
   "novo técnico",
   "independiente del valle",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Aprovou o Joaquín Papa no Mengão? 👇"
 },
 "id": "rfc073",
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
