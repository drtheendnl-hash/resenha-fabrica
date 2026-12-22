#!/usr/bin/env python3
"""Short rfc099 — TESTE do formato "série curiosa numerada" (estudo de 22/12/2026, edição raiz).
Fontes (conferidas em 22/12/2026):
  - Pelé = Edson Arantes do Nascimento; Kaká = Ricardo Izecson dos Santos Leite; Ronaldinho = Ronaldo de Assis Moreira: 90min (https://www.90min.com/pt-br/posts/11-jogadores-que-nao-sao-conhecidos-pelos-seus-reais-nomes) e Wikipédia.
  - Hulk = Givanildo Vieira de Sousa; Ronaldinho = Ronaldo de Assis Moreira: Sportskeeda (https://www.sportskeeda.com/football/5-footballers-go-real-names-kaka-pele) e Wikipédia.
  - Fotos: Wikimedia Commons (licença conferida pelo motor) e, se faltar, a imagem da página da Wikipédia.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Você sabe o nome de verdade desses craques? Parte um.",
 "Pelé se chama Edson Arantes do Nascimento.",
 "Kaká é Ricardo Izecson dos Santos Leite.",
 "Ronaldinho é Ronaldo de Assis Moreira.",
 "E o Hulk? Givanildo Vieira de Sousa."
]
CFG = {
 "escudos": [],
 "quando": "agora",
 "retratos": {
  "pe": {
   "ordem": [
    "commons",
    "materia"
   ],
   "q": "Pelé",
   "materia": [
    "https://pt.wikipedia.org/wiki/Pel%C3%A9"
   ],
   "exigir": [
    "pelé",
    "pele"
   ]
  },
  "ka": {
   "ordem": [
    "commons",
    "materia"
   ],
   "q": "Kaká Milan",
   "materia": [
    "https://pt.wikipedia.org/wiki/Kak%C3%A1"
   ],
   "exigir": [
    "kaká",
    "kaka"
   ]
  },
  "ro": {
   "ordem": [
    "commons",
    "materia"
   ],
   "q": "Ronaldinho Barcelona",
   "materia": [
    "https://pt.wikipedia.org/wiki/Ronaldinho_Ga%C3%BAcho"
   ],
   "exigir": [
    "ronaldinho"
   ]
  },
  "hu": {
   "ordem": [
    "commons",
    "materia"
   ],
   "q": "Hulk Atlético Mineiro",
   "materia": [
    "https://pt.wikipedia.org/wiki/Hulk_(futebolista)"
   ],
   "exigir": [
    "hulk"
   ]
  }
 },
 "clipes": {
  "0": {
   "buscas": [
    {
     "q": "soccer ball kick slow motion",
     "exigir": [
      "ball",
      "soccer",
      "football"
     ],
     "excluir": [
      "fans",
      "crowd",
      "flag",
      "people"
     ]
    }
   ],
   "reserva": [
    "mixkit:bola"
   ]
  }
 },
 "cta": {
  "tipo": "todos",
  "fala": "Qual nome te surpreendeu? Comenta, que a parte dois vem aí."
 },
 "publicar": {
  "titulo": "O nome de verdade desses craques (Parte 1) 🪪 #futebol",
  "descricao": "Parte 1: Pelé é Edson Arantes do Nascimento; Kaká é Ricardo Izecson dos Santos Leite; Ronaldinho é Ronaldo de Assis Moreira; Hulk é Givanildo Vieira de Sousa.\n\nQual nome te surpreendeu? Comenta 👇\n\nFontes: 90min, Sportskeeda e Wikipédia.\nRoteiro e narração com apoio de IA; gráficos gerados por código; fotos do Wikimedia Commons (licenças no creditos.md) ou das páginas citadas; clipe ilustrativo de banco.\n\n#futebol #pele #kaka #ronaldinho #hulk #shorts",
  "tags": [
   "futebol",
   "curiosidades",
   "nome verdadeiro",
   "pelé",
   "kaká",
   "ronaldinho",
   "hulk",
   "resenha fc"
  ],
  "comentario": "Qual nome te surpreendeu? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [
  [
   0,
   0.06,
   "pop",
   0.45
  ],
  [
   1,
   0.06,
   "pop",
   0.45
  ],
  [
   2,
   0.06,
   "pop",
   0.45
  ],
  [
   3,
   0.06,
   "pop",
   0.45
  ],
  [
   4,
   0.06,
   "pop",
   0.45
  ],
  [
   0,
   0.02,
   "impacto",
   0.55
  ]
 ],
 "id": "rfc099"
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
