#!/usr/bin/env python3
"""Short rfc111 — QUIZ de 4 fotos: líder de assistências do Brasileirão 2026 (Josué, Coritiba, 13). Edição neon, trilha tensa.
Fontes (lidas em 29/12/2026, madrugada):
  - Ranking final de assistências do Brasileirão 2026: 365Scores 03/12/2026 (https://www.365scores.com/pt-br/news/magazine/lider-assistencias-brasileirao-2026-josue/: Josué/Coritiba 13, Andreas Pereira/Palmeiras 10, Carrascal e Samuel Lino/Flamengo 9); O Mato Grosso 03/12/2026, fonte Itatiaia (https://omatogrosso.com/garcons-da-serie-a-confira-os-lideres-de-assistencias-do-campeonato-brasileiro-2026/: mesma ordem e números). As duas concordam.
  - Josué renovou com o Coritiba até o fim de 2027: Band 18/12/2026 (https://www.band.com.br/esportes/futebol/coritiba-renova-com-josue-ate-2027-e-surpreende-torcida-com-video); Mixvale 16/12/2026 (https://www.mixvale.com.br/2026/12/16/josue-meia-portugues-renova-com-o-coritiba-ate-o-fim-de-2027/).
  - Observação ao revisor: o Egool (24/08/2026, https://egool.com.br/noticias/palmeiras/palmeiras-andreas-pereira-lidera-assistencias-do-brasileirao-2026-5651) é balanço parcial (Andreas liderava com 10 em 23 jogos): usado só como foto, não como fato. O Mato Grosso diz "Hulk por dois clubes", sem relevância. Os dois balanços são de 03/12, depois da última rodada (02/12).
  - Fotos só de matérias que citam o jogador no título (trava exigir); conferir o rosto na conferência.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem foi o garçom do Brasileirão deste ano, o líder de assistências? Você tem cinco segundos.",
 "Tempo! Foi o Josué, do Coritiba, com treze assistências.",
 "O Andreas Pereira, do Palmeiras, deu dez. Carrascal e Samuel Lino, do Flamengo, deram nove cada.",
 "E o Coritiba já renovou com o Josué até o fim de dois mil e vinte e sete."
]
CFG = {
 "escudos": [],
 "quando": "2026-12-29T18:30:00-03:00",
 "retratos": {
  "jo": {
   "materia": [
    "https://www.bemparana.com.br/esportes/coritiba/josue-e-o-maior-garcom-do-futebol-paranaense-na-serie-a-no-milenio/"
   ],
   "exigir": [
    "josué",
    "josue"
   ]
  },
  "jo2": {
   "materia": [
    "https://www.mixvale.com.br/2026/12/16/josue-meia-portugues-renova-com-o-coritiba-ate-o-fim-de-2027/",
    "https://www.sergipenewsoficial.com/noticia/coritiba-renova-com-josue-e-meia-aponta-metas-para-a-temporada-de-2027",
    "https://www.band.com.br/esportes/futebol/coritiba-renova-com-josue-ate-2027-e-surpreende-torcida-com-video"
   ],
   "exigir": [
    "josué",
    "josue"
   ]
  },
  "an": {
   "materia": [
    "https://egool.com.br/noticias/palmeiras/palmeiras-andreas-pereira-lidera-assistencias-do-brasileirao-2026-5651"
   ],
   "exigir": [
    "andreas"
   ]
  },
  "ca": {
   "materia": [
    "https://netfla.com.br/noticias/carrascal-e-quem-precisa-de-menos-minutos-para-dar-assistencia-no-brasileirao",
    "https://www.flamengorj.com.br/noticia/carrascal-melhor-media-assistencias-brasileirao-gremio/",
    "https://tmc.com.br/esporte/carrascal-vive-temporada-mais-produtiva-da-carreira-e-se-destaca-pelo-flamengo/"
   ],
   "exigir": [
    "carrascal"
   ]
  },
  "li": {
   "materia": [
    "https://netfla.com.br/noticias/samuel-lino-conquista-a-bola-de-ouro-e-flamengo-chega-a-oito-vencedores",
    "https://www.flamengo.com.br/noticias/futebol/samuel-lino-e-eleito-bola-de-ouro-e-flamengo-amplia-recorde-historico-na-premiacao"
   ],
   "exigir": [
    "lino"
   ]
  }
 },
 "clipes": {
  "2": {
   "buscas": [
    {
     "q": "soccer ball goal net",
     "exigir": [
      "ball",
      "goal",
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
  },
  "3": {
   "buscas": [
    {
     "q": "soccer stadium night lights",
     "exigir": [
      "stadium",
      "football",
      "soccer"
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
    "mixkit:estadio"
   ]
  }
 },
 "cta": {
  "tipo": "todos",
  "fala": "Você acertou de primeira? Escreve sim ou não nos comentários."
 },
 "publicar": {
  "titulo": "Quem foi o garçom do Brasileirão 2026? Quiz de 5 segundos ⏱️ #brasileirao",
  "descricao": "Quiz: Josué, do Coritiba, foi o líder de assistências do Brasileirão 2026, com 13. Na sequência vêm Andreas Pereira, do Palmeiras (10), e Carrascal e Samuel Lino, do Flamengo (9 cada). O Coritiba já renovou com Josué até o fim de 2027.\\n\\nVocê acertou de primeira? Sim ou não 👇\\n\\nFontes: 365Scores e O Mato Grosso/Itatiaia (3/12/2026); Band e Mixvale (16 e 18/12/2026).\\nFotos: Bem Paraná, Band, É Gool, TMC e ESPN (imagens ilustrativas, créditos dos fotógrafos nas matérias).\\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos de banco.\\n\\n#brasileirao #coritiba #quiz #shorts",
  "tags": [
   "brasileirão 2026",
   "assistências",
   "josué",
   "coritiba",
   "quiz",
   "resenha fc"
  ],
  "comentario": "Você acertou de primeira? Sim ou não 👇"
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
   0,
   0.02,
   "impacto",
   0.55
  ]
 ],
 "id": "rfc111"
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
