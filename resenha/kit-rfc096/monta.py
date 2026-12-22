#!/usr/bin/env python3
"""Short rfc096 — TESTE do formato "giro do mercado" (estudo de 22/12/2026, edição tv).
Fontes (conferidas em 22/12/2026):
  - Bruno Rodrigues anunciado pelo Grêmio (ex-Palmeiras): Flashscore mercado ao vivo 21/12 (https://www.flashscore.com.br/noticias/mercado-da-bola-ao-vivo/6BbW5mxI/); Jornal do Comércio (https://www.jornaldocomercio.com/esportes/2026/12/1274696-gremio-anuncia-bruno-rodrigues-e-avanca-por-luiz-araujo.html); ABC do ABC.
  - Patrick (Novorizontino) encaminhado ao São Paulo: Flashscore 20/12 (proposta aceita, André Hernan); Tribuna de Jundiaí "São Paulo encaminha primeiro reforço para 2027"; ABC do ABC "São Paulo avança para contratar 1º reforço".
  - Lucas Barbosa (Bragantino) encaminhado ao Palmeiras por R$ 45 milhões: O Liberal 19/12 ("encaminha"); BNews ("acerta compra ... por R$ 45 milhões"); NC News 19/12 ("fecha R$ 45 mi").
  - NÃO usados: tempo de contrato de Bruno Rodrigues (1 fonte), valor por Patrick (1 fonte).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Três clubes grandes mexeram no mercado. Qual desses reforços é o melhor?",
 "O Grêmio anunciou oficialmente o atacante Bruno Rodrigues, que estava no Palmeiras.",
 "O São Paulo encaminhou a contratação do zagueiro Patrick, do Novorizontino.",
 "E o Palmeiras encaminha Lucas Barbosa, do Bragantino, num negócio de quarenta e cinco milhões de reais."
]
CFG = {
 "escudos": [
  "gre",
  "sao",
  "pal",
  "rbb"
 ],
 "escudos_wiki": {
  "nov": "Grêmio Novorizontino"
 },
 "quando": "agora",
 "retratos": {
  "br": {
   "materia": [
    "https://www.jornaldocomercio.com/esportes/2026/12/1274696-gremio-anuncia-bruno-rodrigues-e-avanca-por-luiz-araujo.html",
    "https://abcdoabc.com.br/bruno-rodrigues-ex-palmeiras/",
    "https://tribunadejundiai.com.br/mais/esportes/ex-palmeiras-e-anunciado-no-gremio/",
    "https://boca.com.br/esportes/gremio-confirma-contratacao-de-bruno-rodrigues"
   ],
   "exigir": [
    "bruno rodrigues"
   ]
  },
  "pt": {
   "materia": [
    "https://abcdoabc.com.br/sao-paulo-avanca-para-contratar-1o-reforco",
    "https://tribunadejundiai.com.br/mais/esportes/sao-paulo-encaminha-primeiro-reforco-para-2027/",
    "https://abcdoabc.com.br/sao-paulo-vai-pagar-r-7-milhoes/",
    "https://boca.com.br/esportes/sao-paulo-contratacao-zagueiro-patrick"
   ],
   "exigir": [
    "patrick"
   ]
  },
  "lb": {
   "materia": [
    "https://revistaoeste.com/esporte/lucas-barbosa-palmeiras-quem-e-como-joga/",
    "https://www.oliberal.com/esportes/palmeiras-encaminha-contratacao-de-lucas-barbosa-atacante-do-bragantino-1.1205762",
    "https://www.bnews.com.br/noticias/esporte/gigante-da-serie-a-acerta-compra-de-atacante-revelado-pelo-rival-por-r-45-milhoes.html",
    "https://ncnews.com.br/2026/12/19/palmeiras-fecha-r-45-mi-lucas-barbosa/",
    "https://boca.com.br/esportes/futebol/palmeiras-encaminha-lucas-barbosa-2027"
   ],
   "exigir": [
    "lucas barbosa"
   ]
  }
 },
 "clipes": {
  "0": {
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
  "tipo": "seguir",
  "fala": "Qual desses reforços chega melhor? Comenta aí e segue o Resenha."
 },
 "publicar": {
  "titulo": "Mercado da bola 22/12: Grêmio, São Paulo e Palmeiras 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (22/12/2026): o Grêmio anunciou o atacante Bruno Rodrigues, ex-Palmeiras; o São Paulo encaminhou a contratação do zagueiro Patrick, do Novorizontino; o Palmeiras encaminha Lucas Barbosa, do Bragantino, por R$ 45 milhões.\n\nQual reforço chega melhor? Comenta 👇\n\nFontes: Flashscore (mercado ao vivo), Jornal do Comércio, ABC do ABC, Tribuna de Jundiaí, O Liberal, BNews e NC News (19 a 21/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; fotos das matérias citadas (ilustrativas); escudos para fins informativos; clipe ilustrativo de banco.\n\n#mercadodabola #gremio #saopaulo #palmeiras #shorts",
  "tags": [
   "mercado da bola",
   "gremio",
   "sao paulo",
   "palmeiras",
   "resenha fc"
  ],
  "comentario": "Qual reforço chega melhor? 👇"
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
 "id": "rfc096"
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
