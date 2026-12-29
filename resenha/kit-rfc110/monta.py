#!/usr/bin/env python3
"""Short rfc110 — Giro do mercado da bola 29/12/2026 (Gabigol/Santos, David Neres/Palmeiras, Rochet/Inter Miami). Edição raiz, trilha épica.
Fontes (lidas em 29/12/2026, madrugada; todas 2026):
  - Gabigol (Cruzeiro → Santos), novo empréstimo até o fim de 2027, Santos assume os custos, NÃO oficial: Lance 28/12 15h41 (https://www.lance.com.br/futebol-nacional/cruzeiro-muda-postura-e-encaminha-novo-emprestimo-de-gabigol-ao-santos.html, "encaminha"); O Tempo 28/12 (https://www.otempo.com.br/sports/cruzeiro/2026/12/28/cruzeiro-cede-em-negociacao-e-gabigol-permanecera-emprestado-ao-santos-em-2027, cita ESPN); CNN Brasil 28/12 13h45 (https://cnnbrasil.com.br/esportes/futebol/santos/cruzeiro-e-santos-se-aproximam-de-acordo-por-permanencia-de-gabigol-na-vila-belmiro, ESPN e Itatiaia); Sportbuzz 28/12 13h45 (https://sportbuzz.com.br/futebol/2026/12/28/gabigol-santos-e-cruzeiro-avancam-por-novo-acordo/, ESPN). Observação ao revisor: o status varia (O Tempo mais firme; Lance, CNN e Sportbuzz "encaminha/se aproximam"); valores divergem (Lance R$ 3 mi/mês; Sportbuzz R$ 35 mi/ano via ge); a fala NÃO usa valor, só "avançam" e "segundo a ESPN".
  - David Neres (Napoli → Palmeiras), proposta de 12 milhões de euros, informada por Gianluca Di Marzio (Sky Sport Itália); clubes não confirmaram, relatos divergem se foi entregue: Portal do Palestra 28/12 12h58 (https://portaldopalestra.com.br/palmeiras-oferta-david-neres-napoli-atacante-duvida-janeiro-2027/); Bolavip 28/12 13h37 (https://br.bolavip.com/mercado-da-bola/palmeiras-oferta-12-milhoes-euros-david-neres); Sopa Cultural 28/12 (https://sopacultural.com/mercado-da-bola-hoje-28-dezembro-rochet-gabigol-david-neres-sao-paulo/). Observação ao revisor: a conversão em reais varia (70 a 74 mi) e não vai na fala; fala usa "teria feito" e "os clubes não confirmaram". O Jogo (PT) e A Bola não puderam ser lidos.
  - Rochet (Inter → Inter Miami), 18 meses, até junho de 2028, sem custo (contrato com o Inter termina 31/12), NÃO oficial: Infobae 28/12 (https://www.infobae.com/deportes/2026/12/28/estuvo-en-el-radar-de-boca-fue-verdugo-de-river-jugo-dos-mundiales-y-sera-el-nuevo-arquero-del-inter-miami-de-lionel-messi/, "encaminhado", cita imprensa uruguaia); SpaceMoney 28/12 21h09 (https://www.spacemoney.com.br/esportes/sergio-rochet-inter-miami); Zona Mista 29/12 00h29 (https://zonamista.com.br/de-saida-do-inter-rochet-acerta-com-o-inter-miami-para-jogar-com-messi-e-suarez/, Diego Dominguez e El Pais). Observação ao revisor: a SpaceMoney afirma "acerta" no título mas o corpo diz "relatado"; a fala diz "deve deixar" e "não anunciado".
  - Rochet: sem foto (a og:image da Zona Mista era uma imagem genérica do Inter, identidade não confirmada); cena com clipe de banco + escudos.
  - NÃO usados: valores em reais, salários, Lucas Rodrigues (Goiás x Vasco, sem acordo), Gazeta Esportiva 29/12 (a página é de 2025, descartada).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem mexe no mercado da bola hoje? Santos, Palmeiras e Inter estão no centro das notícias.",
 "O Santos e o Cruzeiro avançam para o Gabigol ficar emprestado por mais um ano, até o fim de dois mil e vinte e sete, segundo a ESPN. Ainda não é oficial.",
 "O Palmeiras teria feito uma proposta de doze milhões de euros ao Napoli por David Neres, segundo o jornalista Gianluca Di Marzio. Os clubes não confirmaram.",
 "E o goleiro Rochet deve deixar o Inter e jogar no Inter Miami até junho de dois mil e vinte e oito. O acerto foi relatado, mas não anunciado."
]
CFG = {
 "escudos": [
  "pal",
  "int",
  "cor"
 ],
 "escudos_wiki": {
  "san": "Santos Futebol Clube",
  "cru": "Cruzeiro Esporte Clube",
  "nap": "Società Sportiva Calcio Napoli",
  "imi": "Inter Miami CF"
 },
 "quando": "2026-12-29T10:30:00-03:00",
 "retratos": {
  "gb1": {
   "materia": [
    "https://www.lance.com.br/futebol-nacional/cruzeiro-muda-postura-e-encaminha-novo-emprestimo-de-gabigol-ao-santos.html"
   ],
   "exigir": [
    "gabigol",
    "gabriel barbosa"
   ]
  },
  "gb2": {
   "materia": [
    "https://cnnbrasil.com.br/esportes/futebol/santos/cruzeiro-e-santos-se-aproximam-de-acordo-por-permanencia-de-gabigol-na-vila-belmiro",
    "https://www.otempo.com.br/sports/cruzeiro/2026/12/28/cruzeiro-cede-em-negociacao-e-gabigol-permanecera-emprestado-ao-santos-em-2027"
   ],
   "exigir": [
    "gabigol",
    "gabriel barbosa"
   ]
  },
  "nr1": {
   "materia": [
    "https://br.bolavip.com/mercado-da-bola/palmeiras-oferta-12-milhoes-euros-david-neres"
   ],
   "exigir": [
    "neres"
   ]
  },
  "nr2": {
   "materia": [
    "https://portaldopalestra.com.br/palmeiras-oferta-david-neres-napoli-atacante-duvida-janeiro-2027/"
   ],
   "exigir": [
    "neres"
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
  },
  "4": {
   "buscas": [
    {
     "q": "soccer ball grass field",
     "exigir": [
      "soccer",
      "football",
      "ball"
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
     "q": "goalkeeper gloves soccer training",
     "exigir": [
      "goalkeeper",
      "soccer",
      "football",
      "gloves"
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
  "tipo": "pergunta",
  "fala": "David Neres vale doze milhões de euros? Responde sim ou não nos comentários."
 },
 "publicar": {
  "titulo": "Mercado da bola 29/12: Gabigol, Neres e Rochet 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (29/12/2026): Santos e Cruzeiro avançam para o Gabigol ficar emprestado até o fim de 2027, segundo a ESPN; o Palmeiras teria feito proposta de 12 milhões de euros ao Napoli por David Neres, segundo Gianluca Di Marzio (os clubes não confirmaram); e o goleiro Rochet deve deixar o Inter e jogar no Inter Miami até junho de 2028. Nenhum desses negócios tinha anúncio oficial até a gravação.\\n\\nDavid Neres vale 12 milhões de euros? Responde sim ou não 👇\\n\\nFontes: Lance!, O Tempo, CNN Brasil, Sportbuzz, Portal do Palestra, Bolavip, Infobae, SpaceMoney e Zona Mista (28 e 29/12/2026).\\nFotos: Lance!, CNN Brasil, O Tempo, Bolavip, Portal do Palestra, Infobae e Zona Mista (imagens ilustrativas, créditos dos fotógrafos nas matérias).\\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\\n\\n#mercadodabola #santos #palmeiras #inter #shorts",
  "tags": [
   "mercado da bola",
   "gabigol",
   "david neres",
   "rochet",
   "resenha fc"
  ],
  "comentario": "David Neres vale 12 milhões de euros? Sim ou não 👇"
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
 "id": "rfc110"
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
