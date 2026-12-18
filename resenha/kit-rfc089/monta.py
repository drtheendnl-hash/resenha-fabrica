#!/usr/bin/env python3
"""Short rfc089 — Corinthians perto de vender André ao Napoli por 10 milhões de euros.
Fontes (conferidas em 18/12/2026):
  - Venda por ~€ 10 mi (R$ 61–62 mi), parcelada até 2029: Sportbuzz 17/12 13h21 (https://sportbuzz.com.br/futebol/2026/12/17/corinthians-acerta-venda-de-andre-ao-napoli-por-valor-abaixo-das-propostas-anteriores/), DGABC 17/12 (https://www.dgabc.com.br/Noticia/4375006/apos-concorrencia-time-europeu-avanca-e-fica-perto-de-joia-do-corinthians), A Folha Hoje 17/12 citando ESPN e UOL (https://afolhahoje.com/corinthians-andre-napoli-negociacao-valor/), Agenda do Poder 17/12 citando ge/UOL (https://agendadopoder.com.br/mercado-bola-vasco-inter-corinthians/).
  - Napoli retirou a oferta de € 15 mi (R$ 93 mi) em 14/12: O Time do Povo 14/12 (https://eotimedopovo.com.br/2026/12/napoli-retira-proposta-andre-corinthians/), Lance! 17/12 (https://www.lance.com.br/corinthians/corinthians-retoma-conversas-com-napoli-e-tenta-fechar-venda-de-andre.html), A Folha Hoje.
  - André pediu rescisão na Justiça por atraso de salários; liminar suspensa pelo TRT-2: Lance!, Sportbuzz, A Folha Hoje, O Time do Povo.
  - Sem anúncio oficial: A Folha Hoje, DGABC.
  - Divergências anotadas: status (Sportbuzz 'acertou'; ESPN 'acordo'; UOL/DGABC 'perto/próximo'): o vídeo diz 'perto'. Parte do Corinthians 60% (Sportbuzz, DGABC) x 70% (UOL): não entra no vídeo. Câmbio R$ 61–62 mi: o vídeo diz 'uns sessenta e um milhões'.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Napoli está perto de levar o André, do Corinthians, por dez milhões de euros.",
 "São uns sessenta e um milhões de reais, pagos em parcelas até dois mil e vinte e nove.",
 "É bem menos que os quinze milhões que o Napoli tinha oferecido e depois retirou.",
 "E o André pediu a rescisão na Justiça por atraso de salário, mas a liminar foi suspensa.",
 "Mesmo assim, ainda não existe anúncio oficial da venda."
]
CFG = {
 "id": "rfc089",
 "escudos": [
  "cor"
 ],
 "escudos_wiki": {"nap": "Società Sportiva Calcio Napoli"},
 "quando": "2026-12-18T19:30:00-03:00",
 "retratos": {
   "a": {
     "materia": [
       "https://eotimedopovo.com.br/2026/12/napoli-retira-proposta-andre-corinthians/",
       "https://tribunadejundiai.com.br/mais/esportes/corinthians-encaminha-venda-de-andre/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   },
   "b": {
     "materia": [
       "https://sportbuzz.com.br/futebol/2026/12/17/corinthians-acerta-venda-de-andre-ao-napoli-por-valor-abaixo-das-propostas-anteriores/",
       "https://tribunadejundiai.com.br/mais/esportes/napoli-mantem-interesse-em-andre-mas-busca-solucao-para-impasse-judicial-com-corinthians/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   },
   "c": {
     "materia": [
       "https://www.lance.com.br/corinthians/corinthians-retoma-conversas-com-napoli-e-tenta-fechar-venda-de-andre.html",
       "https://afolhahoje.com/corinthians-andre-napoli-negociacao-valor/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   },
   "d": {
     "materia": [
       "https://www.bnewssaopaulo.com.br/noticias/esportes/corinthians-recebe-proposta-de-15-milhoes-do-napoli-por-andre.html",
       "https://tribunadejundiai.com.br/mais/esportes/corinthians-deixa-de-lucrar-r-84-milhoes-com-rescisao-de-andre/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   },
   "e": {
     "materia": [
       "https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-corinthians-recebe-proposta-de-quase-r-100-milhoes-por-andre/6H9Ni7mA/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   },
   "f": {
     "materia": [
       "https://tribunadejundiai.com.br/mais/esportes/corinthians-urgencias-podem-acelerar-venda-de-andre/"
     ],
     "exigir": [
       "andré",
       "andre"
     ]
   }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Dez milhões pelo André foi bom negócio pro Corinthians? Comenta e segue o canal."
 },
 "publicar": {
   "titulo": "Corinthians perto de vender André ao Napoli por € 10 milhões 💰 #corinthians",
   "descricao": "O Corinthians está perto de vender o volante André ao Napoli por cerca de 10 milhões de euros (R$ 61 milhões), pagos em parcelas até 2029, segundo Sportbuzz, DGABC e A Folha Hoje (que cita ESPN e UOL). O Napoli tinha retirado a oferta de 15 milhões de euros em 14/12. O jogador pediu a rescisão na Justiça por atraso de salários, e a liminar foi suspensa. Não há anúncio oficial.\n\nVender o André por 10 milhões foi bom negócio? Comenta 👇\n\nFontes: Sportbuzz, DGABC, A Folha Hoje, Lance! e O Time do Povo.\nFotos: O Time do Povo, Sportbuzz, Lance!, BNews, Flashscore e Tribuna de Jundiaí (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.\n\n#corinthians #napoli #andre #shorts",
   "tags": [
     "andre",
     "corinthians",
     "napoli",
     "mercado da bola",
     "resenha fc"
   ],
   "comentario": "Dez milhões pelo André foi bom negócio? 👇"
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
