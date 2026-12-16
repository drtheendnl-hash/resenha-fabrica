#!/usr/bin/env python3
"""Short rfc084 — contrato de Neymar acaba em 31/12 e a renovação não foi anunciada.
Fontes (conferidas em 16/12/2026):
  - Contrato termina em 31/12/2026: Gazeta Esportiva (11/12), Bolavip (12/12), VTV News (02/12).
  - Renovação do jogador pendente, negociada até o fim de 2027: Lance! (02/12), VTV News (02/12), Revista Oeste (13/12), A Tribuna (15/12).
  - Teixeira reeleito em 12/12 com quase 60%: Bolavip (6.061 de 10.190 votos); reeleição também em GazetaWeb e Revista Oeste.
  - Vai renovar com Neymar Pai (CEO): Bolavip, GazetaWeb, Revista Oeste.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O contrato de Neymar com o Santos acaba em quinze dias, e a renovação não foi anunciada.",
 "A conversa é pra ele ficar mais um ano, até o fim de dois mil e vinte e sete.",
 "O presidente Marcelo Teixeira acabou de ser reeleito, com quase sessenta por cento dos votos.",
 "Ele já confirmou que vai renovar com o pai de Neymar, que é o CEO do clube.",
 "Com o filho, por enquanto, falta o anúncio."
]
CFG = {
 "id": "rfc084",
 "escudos": [
  "san"
 ],
 "escudos_wiki": {
  "san": "Santos Futebol Clube"
 },
 "quando": "2026-12-16T19:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://jornaldaorla.com.br/noticias/santos-avanca-para-manter-neymar-apos-temporada-de-21-participacoes-em-gols/",
    "https://somosfanaticos.fans/br/futebol-brasileiro/santos/neymar-futuro-carreira"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "b": {
   "materia": [
    "https://www.lance.com.br/santos/santos-encaminha-renovacao-com-neymar-ate-2027.html",
    "https://www.cnnbrasil.com.br/esportes/futebol/santos/ele-fica-santos-anuncia-renovacao-com-neymar-ate-dezembro-de-2026/"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "c": {
   "materia": [
    "https://br.bolavip.com/santos/marcelo-teixeira-reeleito-presidente-santos"
   ],
   "exigir": [
    "teixeira"
   ]
  },
  "d": {
   "materia": [
    "https://www.gazetaweb.com/noticias/esportes/nacional/marcelo-teixeira-confirma-renovacao-de-neymar-pai-e-aponta-dividas-como-maior-desafio-965147"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "e": {
   "materia": [
    "https://somosfanaticos.fans/br/futebol-brasileiro/santos/neymar-futuro-carreira",
    "https://www.cnnbrasil.com.br/esportes/futebol/santos/ele-fica-santos-anuncia-renovacao-com-neymar-ate-dezembro-de-2026/"
   ],
   "exigir": [
    "neymar"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Neymar fica ou sai do Santos? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Faltam 15 dias e Neymar ainda não renovou 😳 #santos #shorts",
  "descricao": "O contrato de Neymar com o Santos termina em 31/12/2026 e, até a gravação deste vídeo, a renovação do jogador não havia sido anunciada. Marcelo Teixeira, reeleito em 12/12, confirmou que vai renovar com Neymar Pai, CEO do clube. A negociação com o jogador é para mais um ano, até o fim de 2027.\n\nNeymar fica ou sai? Comenta 👇\n\nFontes: Gazeta Esportiva, Lance!, VTV News, Bolavip, GazetaWeb, Revista Oeste e A Tribuna.\nFotos: Jornal da Orla, Lance!, Bolavip, GazetaWeb, Somos Fanáticos e CNN Brasil (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "santos",
   "neymar",
   "renovação",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Neymar fica no Santos em 2027? 👇"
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
