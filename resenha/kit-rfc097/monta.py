#!/usr/bin/env python3
"""Short rfc097 — TESTE do formato "rodada em gráfico" (estudo de 22/12/2026, edição jornal).
Fontes (conferidas em 22/12/2026):
  - 1ª rodada (10 jogos) e datas 27/28 de janeiro, tabela preliminar: ABC do ABC (https://abcdoabc.com.br/brasileirao-2027-cbf-divulga-tabela-completa/).
  - Datas 27 e 28/01 + Grêmio x Bragantino em casa + Juventude visita o Atlético-MG: Jornal do Comércio (https://www.jornaldocomercio.com/esportes/2026/12/1274703-cbf-divulga-tabela-do-brasileiro-de-2027-veja-os-jogos-da-1-rodada.html).
  - Vasco x Corinthians, em casa, 27 ou 28/01: NETVASCO (https://www.netvasco.com.br/n/398682/).
  - Palmeiras e São Paulo em casa na 1ª rodada: O Liberal (título); adversários (Fortaleza, Bahia) só no ABC do ABC: aparecem só nos cartões e na descrição, não na fala.
  - Vila Nova x Flamengo: ABC do ABC; Diário do Rio (tabela de Fla/Flu/Vasco) — conferir antes de publicar.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Já sabe contra quem o seu time estreia no Brasileirão de dois mil e vinte e sete?",
 "A primeira rodada está marcada para vinte e sete e vinte e oito de janeiro. E já começa com clássico: Vasco e Corinthians.",
 "O Grêmio recebe o Bragantino, e o Atlético Mineiro pega o Juventude, em casa.",
 "E o Flamengo estreia fora, contra o Vila Nova. A tabela ainda é preliminar."
]
CFG = {
 "escudos": [
  "flu",
  "vas",
  "cor",
  "pal",
  "sao",
  "gre",
  "rbb",
  "cam",
  "fla"
 ],
 "escudos_wiki": {
  "mir": "Mirassol Futebol Clube",
  "for": "Fortaleza Esporte Clube",
  "bah": "Esporte Clube Bahia",
  "nvz": "Grêmio Novorizontino",
  "cfc": "Coritiba Foot Ball Club",
  "juv": "Esporte Clube Juventude",
  "cap": "Club Athletico Paranaense",
  "san": "Santos Futebol Clube",
  "vtb": "Esporte Clube Vitória",
  "cru": "Cruzeiro Esporte Clube",
  "vnv": "Vila Nova Futebol Clube"
 },
 "quando": "agora",
 "retratos": {},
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
  "1": {
   "buscas": [
    {
     "q": "empty football stadium aerial",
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
  "2": {
   "buscas": [
    {
     "q": "soccer field grass aerial",
     "exigir": [
      "field",
      "football",
      "soccer",
      "grass"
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
    "mixkit:jogo"
   ]
  },
  "3": {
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
  }
 },
 "cta": {
  "tipo": "todos",
  "fala": "Qual jogo da primeira rodada você não perde? Comenta aí."
 },
 "publicar": {
  "titulo": "Brasileirão 2027: a 1ª rodada inteira, jogo por jogo 📅 #brasileirao",
  "descricao": "Brasileirão 2027, 1ª rodada (27 e 28/01/2027, tabela preliminar da CBF): Fluminense x Mirassol, Vasco x Corinthians, Palmeiras x Fortaleza, São Paulo x Bahia, Novorizontino x Coritiba, Atlético-MG x Juventude, Grêmio x Bragantino, Athletico-PR x Santos, Vitória x Cruzeiro e Vila Nova x Flamengo.\n\nQual jogo você não perde? Comenta 👇\n\nFontes: ABC do ABC, Jornal do Comércio, NETVASCO, O Liberal (19 e 20/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#brasileirao #brasileirao2027 #shorts",
  "tags": [
   "brasileirão 2027",
   "tabela",
   "primeira rodada",
   "resenha fc"
  ],
  "comentario": "Qual jogo da 1ª rodada você não perde? 👇"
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
 "id": "rfc097"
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
