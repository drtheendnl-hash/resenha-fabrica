#!/usr/bin/env python3
"""Short rfc070 — Corinthians ainda pode ser rebaixado fora de campo (11/12/2026).
Fontes (01 a 10/12/2026; duas ou mais concordam):
  - 12º lugar com 47 pontos; Botafogo 17º com 43, Inter 18º com 41: Central do Timão e Diário do Pará (02/12).
  - Perda de 6 pontos se não pagar até 31/12 (cerca de R$ 6 milhões / US$ 1,1 mi): DGABC (01 e 10/12), ESPN (10/12), CartaCapital (10/12), Futebol Interior (10/12).
    Com 41 pontos cairia (e o Botafogo se salvaria): CartaCapital, Flashscore.pt, ESPN. Fontes variam entre 'pode perder' e 'perde'; usado 'pode'.
  - Adiantamento de R$ 65 milhões com a XP acertado; depósito NÃO confirmado até 10/12: Placar, ESPN, DGABC, CartaCapital (10/12).
  - André obteve liminar (09/12) para rescindir alegando salários e FGTS atrasados; mérito ainda será julgado: O Liberal, TV Sim, DGABC, Flashscore.pt.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "id": "rfc070",
 "linhas": [
  "O Corinthians ainda pode ser rebaixado. Fora de campo!",
  "O time terminou o Brasileirão com quarenta e sete pontos, mas a Fifa pode tirar seis.",
  "Com quarenta e um, o Timão cairia. E quem se salvaria era o Botafogo.",
  "Pra evitar, tem que pagar cerca de seis milhões de reais até trinta e um de dezembro.",
  "O clube já acertou um adiantamento de sessenta e cinco milhões pra pagar dívidas.",
  "E o volante André ainda ganhou uma liminar pra sair, por salário atrasado."
 ],
 "escudos": [
  "cor",
  "bot"
 ],
 "quando": "2026-12-11T11:30:00-03:00",
 "retratos": {
  "grupo": {
   "materia": [
    "https://www.flashscore.pt/noticias/futebol-serie-a-corinthians-consegue-novo-financiamento-e-afasta-risco-de-queda-para-a-serie-b/WtlrJmZj/"
   ],
   "exigir": [
    "corinthians"
   ]
  },
  "campo": {
   "materia": [
    "https://centraldotimao.com.br/noticias/corinthians-encerra-brasileirao-na-12a-colocacao-e-garante-vaga-na-sul-americana-confira-a-classificacao-final/"
   ],
   "exigir": [
    "corinthians"
   ]
  },
  "botafogo": {
   "materia": [
    "https://www.lance.com.br/botafogo/olho-nos-cofres-e-no-calendario-botafogo-ve-2027-com-planejamento-delicado-na-serie-b.html"
   ],
   "exigir": [
    "botafogo"
   ]
  },
  "sede": {
   "materia": [
    "https://www.dgabc.com.br/Noticia/4371824/mais-seis-entenda-novos-transfer-bans-do-corinthians-e-o-risco-de-queda"
   ],
   "exigir": [
    "corinthians"
   ]
  },
  "diretoria": {
   "materia": [
    "https://placar.com.br/brasileirao/corinthians-fecha-acordo-para-pagamento-de-transfer-bans-e-salarios-atrasados/",
    "https://www.dgabc.com.br/Noticia/4373554/corinthians-consegue-socorro-milionario-para-quitar-dividas-e-transfer-bans"
   ],
   "exigir": [
    "corinthians"
   ]
  },
  "andre": {
   "materia": [
    "https://flashscore.pt/noticias/futebol-serie-a-justica-autoriza-andre-a-deixar-o-corinthians-em-decisao-provisoria/Ktwf7bBc"
   ],
   "exigir": [
    "andré"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "O Timão paga a tempo? Comenta aí e segue o canal pra acompanhar."
 },
 "publicar": {
  "titulo": "Corinthians ainda pode ser REBAIXADO fora de campo 😳 #corinthians",
  "descricao": "O Corinthians terminou o Brasileirão 2026 em 12º, com 47 pontos, mas pode perder 6 pontos na Fifa se não pagar cerca de R$ 6 milhões em dívidas até 31/12. Com 41, cairia, e o Botafogo se salvaria. O clube acertou um adiantamento de R$ 65 milhões com a XP (depósito ainda não confirmado até 10/12). Já o volante André obteve uma liminar para rescindir, alegando salários atrasados (decisão provisória).\n\nO Timão paga a tempo? Comenta 👇\n\nFontes: ESPN, Diário do Grande ABC, CartaCapital, Placar, Flashscore.pt, O Liberal, TV Sim Brasil, Central do Timão e Diário do Pará (01 a 10/12/2026).\nFotos das matérias citadas: Flashscore.pt, Central do Timão, Lance!, Diário do Grande ABC e Placar (uso editorial; imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "corinthians",
   "rebaixamento",
   "fifa",
   "transfer ban",
   "brasileirão",
   "resenha fc"
  ],
  "comentario": "O Corinthians paga a tempo? 👇"
 },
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
