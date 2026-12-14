#!/usr/bin/env python3
"""Short rfc079 — Internacional encaminha Jair Ventura para a Série B 2027.
Fontes (conferidas em 14/12/2026, 05h; publicadas em 12/12):
  - Acerto encaminhado, sem anúncio oficial: Itatiaia, Lance, Flashscore (cita ge e GZH), Terra, Bolavip.
  - Roberto Melo eleito em 12/12 com 77,97% dos votos: Itatiaia, Lance, Bolavip, Terra.
  - Ventura saiu do Vitória no início de novembro: Lance (02/11), Flashscore.
  - Comandou Atlético-GO e Avaí na Série B: Lance, Terra.
  - Inter disputa a Série B em 2027: Itatiaia, Terra, Bolavip.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Inter já escolheu o técnico pra Série B, e o nome é Jair Ventura.",
 "O acerto está encaminhado, mas até a manhã desta segunda não tinha anúncio oficial.",
 "Quem toca o acordo é Roberto Melo, eleito presidente no sábado com quase setenta e oito por cento dos votos.",
 "Ventura está livre desde novembro, quando saiu do Vitória.",
 "E ele já comandou Atlético Goianiense e Avaí na Série B."
]
CFG = {
 "id": "rfc079",
 "escudos": [
  "int"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-14T11:30:00-03:00",
 "retratos": {
  "banco": {
   "materia": [
    "https://www.flashscore.com.br/noticias/internacional-encaminha-contratacao-de-jair-ventura-apos-eleicao-de-roberto-melo/4Y23exOh/",
    "https://br.bolavip.com/internacional/inter-contratacao-jair-ventura",
    "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/internacional/jair-ventura-ganha-forca-para-assumir-comando-tecnico-do-internacional-apos-eleicao/"
   ],
   "exigir": [
    "ventura"
   ]
  },
  "melo": {
   "materia": [
    "https://www.lance.com.br/internacional/novo-presidente-do-inter-tem-acordo-encaminhado-com-tecnico-ex-corinthians-e-botafogo.html",
    "https://www.terra.com.br/esportes/internacional/roberto-melo-e-o-novo-presidente-do-internacional,a16d2408c39fb711122b7a65ea9e1d5980rleaq4.html"
   ],
   "exigir": [
    "presidente"
   ]
  },
 "curriculo": {
   "materia": [
    "https://www.terra.com.br/esportes/internacional/jair-ventura-e-o-novo-tecnico-do-internacional,d8faeee794a957b7b91f4f11cfa325fb45af588l.html",
    "https://br.bolavip.com/internacional/inter-contratacao-jair-ventura"
   ],
   "exigir": [
    "ventura"
   ]
  },
  "bone": {
   "materia": [
    "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/internacional/jair-ventura-ganha-forca-para-assumir-comando-tecnico-do-internacional-apos-eleicao/",
    "https://br.bolavip.com/internacional/inter-contratacao-jair-ventura",
    "https://www.terra.com.br/esportes/internacional/novo-presidente-do-internacional-tem-acerto-encaminhado-com-jair-ventura,7c77324358a6f6e1ebdf31097a68ce5bo1pywejy.html"
   ],
   "exigir": [
    "ventura"
   ]
  },
  "arena": {
   "materia": [
    "https://www.terra.com.br/esportes/internacional/novo-presidente-do-internacional-tem-acerto-encaminhado-com-jair-ventura,7c77324358a6f6e1ebdf31097a68ce5bo1pywejy.html",
    "https://br.bolavip.com/internacional/inter-contratacao-jair-ventura",
    "https://www.flashscore.com.br/noticias/internacional-encaminha-contratacao-de-jair-ventura-apos-eleicao-de-roberto-melo/4Y23exOh/"
   ],
   "exigir": [
    "ventura"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "Jair Ventura é o nome certo pra subir o Inter? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Inter escolhe o técnico: Jair Ventura 😳 #internacional #shorts",
  "descricao": "O Internacional tem acerto encaminhado com Jair Ventura para a Série B de 2027 (situação na manhã de 14/12, sem anúncio oficial). Roberto Melo foi eleito presidente no sábado (12/12) com 77,97% dos votos. Ventura saiu do Vitória em novembro e já comandou Atlético-GO e Avaí na Série B.\n\nÉ o nome certo? Comenta 👇\n\nFontes: Itatiaia, Lance!, Flashscore, Terra e Bolavip.\nFotos: Flashscore, Lance!, Terra, Itatiaia e Bolavip (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "internacional",
   "inter",
   "jair ventura",
   "roberto melo",
   "série b",
   "resenha fc"
  ],
  "comentario": "Jair Ventura sobe o Inter? 👇"
 },
 "grade": "vermelho",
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
