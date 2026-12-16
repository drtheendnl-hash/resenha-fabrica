#!/usr/bin/env python3
"""Short rfc083 — Corinthians suspende a rescisão de Yuri Alberto (15/12/2026).
Fontes (conferidas em 16/12/2026):
  - TRT-2 (Thereza Christina Nahas) suspende em caráter provisório a rescisão e a liberação para assinar com outro clube, 15/12:
    Metrópoles, Placar, SBT News, Identidade Corinthiana, Lei em Campo.
  - Liminar de 11/12 havia liberado o jogador; cobra salários e FGTS atrasados: Metrópoles, Placar, SBT Sports, Tupi.
  - Mérito não julgado: Lei em Campo, SBT News.
  - Divergência: cargo da magistrada (juíza/desembargadora/relatora); o vídeo não cita o nome nem o cargo.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Reviravolta: a saída de Yuri Alberto do Corinthians está suspensa.",
 "Na sexta, uma liminar tinha liberado o atacante, que cobra salários e FGTS atrasados.",
 "Ontem, o Corinthians conseguiu suspender essa decisão no Tribunal do Trabalho.",
 "Com isso, por enquanto, ele não pode assinar com outro clube.",
 "Mas é provisório: o caso ainda não foi julgado."
]
CFG = {
 "id": "rfc083",
 "escudos": [
  "cor"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-16T11:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://www.tupi.fm/esportes/corinthians-recorre-justica-yuri-alberto/",
    "https://sbtnews.sbt.com.br/noticia/brasil/justica-suspende-rescisao-e-barra-saida-de-yuri-alberto-do-corinthians"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "b": {
   "materia": [
    "https://eotimedopovo.com.br/2026/12/yuri-alberto-corinthians-estuda-recurso-liminar/",
    "https://placar.com.br/brasil/corinthians-obtem-liminar-e-suspende-rescisao-de-yuri-alberto/"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "c": {
   "materia": [
    "https://identidadecorinthiana.com/corinthians/corinthians-liminar-yuri/",
    "https://sbtnews.sbt.com.br/noticia/brasil/justica-suspende-rescisao-e-barra-saida-de-yuri-alberto-do-corinthians"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "d": {
   "materia": [
    "https://40graus.com.br/corinthians-suspende-rescisao-yuri-alberto/",
    "https://placar.com.br/brasil/corinthians-obtem-liminar-e-suspende-rescisao-de-yuri-alberto/"
   ],
   "exigir": [
    "yuri"
   ]
  },
  "e": {
   "materia": [
    "https://sports.sbt.com.br/noticia/corinthians/corinthians-pede-na-justica-queda-de-liminar-de-yuri-alberto",
    "https://placar.com.br/brasil/corinthians-obtem-liminar-e-suspende-rescisao-de-yuri-alberto/"
   ],
   "exigir": [
    "yuri"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "O Yuri joga no Timão em dois mil e vinte e sete? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Reviravolta: saída de Yuri Alberto é suspensa 😳 #corinthians #shorts",
  "descricao": "Yuri Alberto segue no Corinthians, por enquanto. Na terça (15/12), a juíza Thereza Christina Nahas, do TRT-2, suspendeu de forma provisória a rescisão que uma liminar de 11/12 havia concedido. O mérito ainda não foi julgado.\n\nO Yuri veste essa camisa em 2027? Comenta 👇\n\nFontes: Metrópoles, Placar, SBT News, Identidade Corinthiana e Lei em Campo.\nFotos: Tupi, É o Time do Povo, Identidade Corinthiana, 40graus, SBT Sports, Placar e SBT News (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "corinthians",
   "yuri alberto",
   "liminar",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "O Yuri joga no Corinthians em 2027? 👇"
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
