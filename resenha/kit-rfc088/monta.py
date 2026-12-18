#!/usr/bin/env python3
"""Short rfc088 — Milan estaria disposto a pagar até 80 milhões de euros por Endrick (Real Madrid resiste).
Fontes (conferidas em 18/12/2026):
  - Milan disposto a pagar € 70–80 mi (R$ 432–494 mi) pela compra definitiva, aceitando a cláusula de recompra do Real; Real resiste em liberar; Mourinho quer manter: Lance! 17/12 (https://www.lance.com.br/futebol-internacional/milan-aceita-pagar-ate-e-80-milhoes-por-endrick-mas-real-madrid-resiste-em-liberar.html), FootballTransfers (https://www.footballtransfers.com/en/transfer-news/es-la-liga/2026/12/endrick-wants-ac-milan-move-as-real-madrid-stand-firm), BPMoney (https://bpmoney.com.br/internacional/milan-oferta-endrick-real-madrid/), El Goldigital (https://www.elgoldigital.com/futbol/real-madrid-cf/endrick-milan-oferta-80-millones-real-madrid-mourinho/).
  - Poucos minutos em campo: 159 min em 8 jogos (FootballTransfers, El Goldigital), 171 min em 9 jogos (Lance!, conta o jogo de 13/12). Vale "menos de 200 minutos".
  - Divergência anotada: estado da oferta (disposição segundo Lance!/FootballTransfers/BPMoney; oferta oficial 'nos próximos dias' segundo El Goldigital): o vídeo diz 'estaria disposto'.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Milan estaria disposto a pagar até oitenta milhões de euros pelo Endrick.",
 "É quase quinhentos milhões de reais, e o clube topa até a cláusula de recompra que o Real exige.",
 "Só que o Real Madrid resiste em liberar o atacante.",
 "O Mourinho quer o Endrick no elenco, e ele jogou menos de duzentos minutos nesta temporada.",
 "Por enquanto, o Milan só falou em disposição, e a resposta do Real ainda não saiu."
]
CFG = {
 "id": "rfc088",
 "escudos": [
  "rma"
 ],
 "escudos_wiki": {"mil": "Associazione Calcio Milan"},
 "quando": "2026-12-18T11:30:00-03:00",
 "retratos": {
   "a": {
     "materia": [
       "https://bpmoney.com.br/internacional/milan-oferta-endrick-real-madrid/"
     ],
     "exigir": [
       "endrick"
     ]
   },
   "b": {
     "materia": [
       "https://www.fichajes.net/noticias/ac-milan-acelera-sacar-endrick-real-madrid-enero-20261123.html"
     ],
     "exigir": [
       "endrick"
     ]
   },
   "c": {
     "materia": [
       "https://www.elgoldigital.com/futbol/real-madrid-cf/endrick-milan-oferta-80-millones-real-madrid-mourinho/"
     ],
     "exigir": [
       "endrick"
     ]
   },
   "d": {
     "materia": [
       "https://www.lance.com.br/futebol-internacional/milan-aceita-pagar-ate-e-80-milhoes-por-endrick-mas-real-madrid-resiste-em-liberar.html"
     ],
     "exigir": [
       "endrick"
     ]
   },
   "e": {
     "materia": [
       "https://muitainformacao.com.br/esporte/milan-prepara-oferta-de-r-454-milhoes-por-endrick-mas-mourinho-dificulta-saida-do-real-madrid/",
       "https://acritica.net/esportes/futebol/milan-prepara-oferta-de-ate-r-445-milhoes-para-contratar-endrick-diz-imprensa-italiana/"
     ],
     "exigir": [
       "endrick"
     ]
   },
   "f": {
     "materia": [
       "https://www.lance.com.br/fora-de-campo/endrick-vira-assunto-entre-europeus-apos-derrota-do-real-madrid-incrivel.html"
     ],
     "exigir": [
       "endrick"
     ]
   }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "O Endrick deve ir pro Milan ou ficar no Real? Comenta e segue o canal."
 },
 "publicar": {
   "titulo": "Milan pode pagar até 80 milhões de euros por Endrick 💰 #endrick",
   "descricao": "O Milan estaria disposto a pagar entre 70 e 80 milhões de euros (cerca de R$ 432 a 494 milhões) por Endrick, aceitando a cláusula de recompra que o Real Madrid exige, segundo Lance!, FootballTransfers e BPMoney. O Real resiste em liberar, e o técnico Mourinho quer o atacante no elenco. Não há confirmação de oferta oficial aceita.\n\nEndrick: fica ou vai? Comenta 👇\n\nFontes: Lance!, FootballTransfers, BPMoney e El Goldigital.\nFotos: BPMoney, Fichajes.net, El Goldigital, Lance! e Muita Informação (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.\n\n#endrick #realmadrid #milan #shorts",
   "tags": [
     "endrick",
     "milan",
     "real madrid",
     "mercado da bola",
     "resenha fc"
   ],
   "comentario": "Endrick fica no Real ou vai pro Milan? 👇"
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
