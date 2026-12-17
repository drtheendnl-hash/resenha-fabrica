#!/usr/bin/env python3
"""Short rfc087 — Richarlison pede para jogar no Vasco.
Fontes (conferidas em 17/12/2026):
  - Pediu aos empresários que procurassem o Vasco (info de Lucas Pedrosa/CazéTV): Lance! 16/12 (https://www.lance.com.br/vasco/richarlison-pede-para-jogar-no-vasco-e-clube-discute-negociacao-com-o-tottenham.html), Trivela (https://trivela.com.br/inglaterra/richarlison-pedde-jogar-vasco-negocia-tottenham-janeiro/), Tupi (https://www.tupi.fm/esportes/richarlison-pede-para-jogar-no-vasco-e-empresarios-se-reunem-com-o-clube-para-tentar-viabilizar-contratacao/).
  - Vasco já conversa com o Tottenham: Lance!, Trivela, Tupi, VAVEL (https://www.vavel.com/br/futebol/2026/12/16/vasco/1284080-richarlison-prioriza-o-vasco-e-clube-abre-negociacao-com-o-tottenham-para-2027.html). Nada fechado.
  - Dois jogos na temporada (último em 13/10), fora dos planos: Lance!, Tupi.
  - Proposta do Trabzonspor: Lance!, Tupi.
  - Frase "Um dia vou realizar esse sonho...": Lance! (duas matérias, https://www.lance.com.br/fora-de-campo/richarlison-se-manifesta-apos-interesse-do-vasco-veja.html); é da janela anterior.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Richarlison, do Tottenham, pediu pra jogar no Vasco.",
 "Segundo a CazéTV, ele mandou os empresários procurarem o clube, que já conversa com os ingleses.",
 "Ele só jogou duas vezes nesta temporada e está fora dos planos.",
 "Mas não tem nada fechado: um time turco, o Trabzonspor, também fez proposta.",
 "E ele já avisou: um dia vou realizar esse sonho, que é meu, do meu avô, da minha família."
]
CFG = {
 "id": "rfc087",
 "escudos": [
  "vas"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-17T19:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://www.vavel.com/br/futebol/2026/12/16/vasco/1284080-richarlison-prioriza-o-vasco-e-clube-abre-negociacao-com-o-tottenham-para-2027.html",
    "https://surgiu.com.br/2026/12/16/richarlison-toma-decisao-sobre-o-futuro-e-movimenta-bastidores-do-vasco/"
   ],
   "exigir": [
    "richarlison"
   ]
  },
  "b": {
   "materia": [
    "https://trivela.com.br/inglaterra/richarlison-pedde-jogar-vasco-negocia-tottenham-janeiro/"
   ],
   "exigir": [
    "richarlison"
   ]
  },
  "c": {
   "materia": [
    "https://www.lance.com.br/fora-de-campo/richarlison-se-manifesta-apos-interesse-do-vasco-veja.html"
   ],
   "exigir": [
    "richarlison"
   ]
  },
  "d": {
   "materia": [
    "https://www.tupi.fm/esportes/richarlison-pede-para-jogar-no-vasco-e-empresarios-se-reunem-com-o-clube-para-tentar-viabilizar-contratacao/"
   ],
   "exigir": [
    "richarlison"
   ]
  },
  "e": {
   "materia": [
    "https://www.supervasco.com/noticias/bruno-andrade-comenta-especulacoes-envolvendo-richarlison-no-vasco-461964.html"
   ],
   "exigir": [
    "richarlison"
   ]
  },
  "f": {
   "materia": [
    "https://www.lance.com.br/vasco/richarlison-pede-para-jogar-no-vasco-e-clube-discute-negociacao-com-o-tottenham.html"
   ],
   "exigir": [
    "richarlison"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "E aí, Richarlison vem pro Vasco? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Richarlison pede pra jogar no Vasco 👀 #vasco #shorts",
  "descricao": "Richarlison pediu aos empresários que procurassem o Vasco, que já conversa com o Tottenham (informação de Lucas Pedrosa, da CazéTV). Nada está fechado: o Trabzonspor, da Turquia, também fez proposta.\n\nA frase do jogador: \"Um dia vou realizar esse sonho, que é meu, do meu avô, da minha família: jogar no Vasco\".\n\nVem ou não vem? Comenta 👇\n\nFontes: Lance!, Trivela, Super Rádio Tupi e VAVEL.\nFotos: VAVEL, Trivela, Lance!, Tupi e SuperVasco (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.\n\n#vasco #richarlison #shorts",
  "tags": [
   "vasco",
   "richarlison",
   "tottenham",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Richarlison no Vasco em 2027: vai acontecer? 👇"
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
