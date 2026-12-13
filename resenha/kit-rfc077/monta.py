#!/usr/bin/env python3
"""Short rfc077 — liminar libera Yuri Alberto do Corinthians (decisão de 11/12/2026).
Fontes (conferidas em 13/12/2026, duas ou mais concordam):
  - Liminar da Justiça do Trabalho em 11/12, rescisão provisória, pode assinar com outro clube: Gazeta Esportiva, ESPN, Vavel, TVSim.
  - Alegação de salários e FGTS atrasados: ESPN, Vavel, TVSim.
  - Corinthians fala em "oportunismo" e cita cláusula de R$ 500 milhões (nacional): ESPN, O Time do Povo, Mixvale.
  - Clube citou possível ida ao Flamengo no processo: ESPN, O Time do Povo. Sem proposta confirmada: TVSim.
  - Liminar é provisória, o clube deve recorrer: Gazeta Esportiva, TVSim.
  - Fotos: Terra, Futebol Interior, Vavel, Mixvale, Coluna do Fla, O Time do Povo.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Yuri Alberto ganhou na Justiça o direito de deixar o Corinthians. Por enquanto.",
 "Ele cobra salários e FGTS atrasados, e saiu uma liminar na sexta.",
 "Com essa decisão, o atacante já pode assinar com outro clube.",
 "O Corinthians fala em oportunismo, pra sair sem pagar quinhentos milhões de cláusula.",
 "O clube citou o Flamengo no processo, mas não há proposta confirmada. E ainda cabe recurso."
]
CFG = {
 "id": "rfc077",
 "escudos": [
  "cor"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-13T11:30:00-03:00",
 "retratos": {
  "gol": {
   "materia": [
    "https://www.terra.com.br/esportes/corinthians/justica-toma-decisao-oficial-sobre-yuri-alberto-no-corinthians,6ac4868ed1d28ef25c57f8c762d59d44azil0im3.html"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "jogo": {
   "materia": [
    "https://www.futebolinterior.com.br/yuri-alberto-liminar-corinthians/"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "treino": {
   "materia": [
    "https://www.vavel.com/br/futebol/2026/12/11/corinthians/1283338-justica-concede-liminar-e-determina-liberacao-imediata-de-yuri-alberto-pelo-corinthians.html",
    "https://eotimedopovo.com.br/2026/12/yuri-alberto-liminar-rescisao-corinthians-justica/"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "costas": {
   "materia": [
    "https://www.mixvale.com.br/2026/12/12/justica-libera-yuri-alberto-do-corinthians-apos-clube-citar-flamengo-e-multa-de-r-500-milhoes/"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "serio": {
   "materia": [
    "https://colunadofla.com/2026/12/corinthians-cita-flamengo-na-justica-e-detona-yuri-alberto"
   ],
   "exigir": [
    "yuri"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Quem tem razão: o Yuri ou o Corinthians? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Justiça libera Yuri Alberto do Corinthians 😳 #corinthians #shorts",
  "descricao": "Yuri Alberto conseguiu na Justiça do Trabalho uma liminar (11/12) que rescinde provisoriamente o contrato com o Corinthians. Ele cobra salários, FGTS e outros valores; o clube fala em oportunismo e a decisão ainda pode ser revista.\n\nQuem tem razão: o Yuri ou o Corinthians? Comenta 👇\n\nFontes: Gazeta Esportiva, ESPN, Vavel, TVSim, O Time do Povo e Mixvale.\nFotos: Terra, Futebol Interior, Vavel, Mixvale, Coluna do Fla e O Time do Povo (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "corinthians",
   "yuri alberto",
   "flamengo",
   "mercado da bola",
   "liminar",
   "resenha fc"
  ],
  "comentario": "Quem tem razão nessa: o Yuri ou o Corinthians? 👇"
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
