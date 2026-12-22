#!/usr/bin/env python3
"""Short rfc099 — TESTE do formato "série curiosa numerada" (estudo de 22/12/2026, edição raiz).
Fontes (conferidas em 22/12/2026):
  - Pelé = Edson Arantes do Nascimento; Kaká = Ricardo Izecson dos Santos Leite; Ronaldinho = Ronaldo de Assis Moreira: 90min (https://www.90min.com/pt-br/posts/11-jogadores-que-nao-sao-conhecidos-pelos-seus-reais-nomes) e Wikipédia.
  - Hulk = Givanildo Vieira de Sousa; Ronaldinho = Ronaldo de Assis Moreira: Sportskeeda (https://www.sportskeeda.com/football/5-footballers-go-real-names-kaka-pele) e Wikipédia.
  - Fotos: Wikimedia Commons (licença conferida pelo motor) e, se faltar, a imagem da página da Wikipédia.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Você sabe o nome de verdade desses craques? Parte um.",
 "Pelé se chama Edson Arantes do Nascimento.",
 "Kaká é Ricardo Izecson dos Santos Leite.",
 "Ronaldinho é Ronaldo de Assis Moreira.",
 "E o Hulk? Givanildo Vieira de Sousa."
]
CFG = {
 "escudos": [],
 "quando": "agora",
 "retratos": {
  "pe": {
   "materia": [
    "https://www.lance.com.br/santos/santos-publica-homenagem-a-pele-nas-redes-sociais.html",
    "https://www.folhape.com.br/esportes/dois-anos-sem-pele-santos-e-cbf-prestam-homenagem-ao-rei-do-futebol/381239/",
    "https://www.lance.com.br/futebol-internacional/barcelona-relembra-tres-vezes-em-que-pele-jogou-com-o-santos-no-camp-nou.html",
    "https://trivela.com.br/pele/"
   ],
   "exigir": [
    "pelé",
    "pele"
   ],
   "q": "Pelé"
  },
  "ka": {
   "materia": [
    "https://www.flashscore.com.br/noticias/futebol-serie-a-kaka-volta-ao-san-siro-antes-de-derbi-e-entra-no-hall-da-fama-do-milan/KG5aXX8L/",
    "https://www.folhape.com.br/esportes/kaka-ancelotti-selecao/412295/",
    "https://www.band.com.br/esportes/futebol/kaka-diz-que-aceitaria-atuar-com-ancelotti-na-selecao-se-surgir-oportunidade-estou-pronto",
    "https://www.itatiaia.com.br/esportes/futebol/selecao-brasileira/kaka-e-direto-ao-falar-sobre-chance-de-auxiliar-ancelotti-na-selecao/"
   ],
   "exigir": [
    "kaká",
    "kaka"
   ],
   "q": "Kaká"
  },
  "ro": {
   "materia": [
    "https://www.opovo.com.br/esportes/2026/10/24/ronaldinho-gaucho-anuncia-volta-aos-gramados-pelo-italiano-ravenna.html",
    "https://www.folhape.com.br/esportes/ronaldinho-ravenna-serie-c-italiana/520337/",
    "https://ohoje.com/2026/11/15/ronaldinho-gaucho-reestreia-no-futebol-aos-46-anos-e-participa-de-vitoria-do-ravenna/"
   ],
   "exigir": [
    "ronaldinho"
   ],
   "q": "Ronaldinho"
  },
  "hu": {
   "materia": [
    "https://www.flashscore.com.br/noticias/futebol-mineiro-hulk-esquece-flu-estreia-em-2026-e-garante-que-cumprira-contrato-com-o-atletico-mg/fR1fWYvf/",
    "https://www.flashscore.com.br/noticias/futebol-brasileirao-betano-hulk-nega-pedido-de-rescisao-no-atletico-mg-e-faz-desabafo-sobre-desvalorizacao/no6EjSmT/",
    "https://www.flashscore.com.br/noticias/futebol-serie-a-betano-hulk-despede-se-do-atletico-mg-com-homenagem-dos-adeptos-sem-palavras-para-agradecer/n7waT81S/"
   ],
   "exigir": [
    "hulk"
   ],
   "q": "Hulk footballer"
  }
 },
 "clipes": {
  "0": {
   "buscas": [
    {
     "q": "soccer ball on grass close up",
     "exigir": [
      "ball",
      "soccer",
      "football"
     ],
     "excluir": [
      "fans",
      "crowd",
      "flag",
      "people",
      "feet",
      "legs",
      "child",
      "kid",
      "boy",
      "girl"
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
  "fala": "Qual nome te surpreendeu? Comenta, que a parte dois vem aí."
 },
 "publicar": {
  "titulo": "O nome de verdade desses craques (Parte 1) 🪪 #futebol",
  "descricao": "Parte 1: Pelé é Edson Arantes do Nascimento; Kaká é Ricardo Izecson dos Santos Leite; Ronaldinho é Ronaldo de Assis Moreira; Hulk é Givanildo Vieira de Sousa.\n\nQual nome te surpreendeu? Comenta 👇\n\nFontes: 90min, Sportskeeda e Wikipédia.\nRoteiro e narração com apoio de IA; gráficos gerados por código; fotos do Wikimedia Commons (licenças no creditos.md) ou das páginas citadas; clipe ilustrativo de banco.\n\n#futebol #pele #kaka #ronaldinho #hulk #shorts",
  "tags": [
   "futebol",
   "curiosidades",
   "nome verdadeiro",
   "pelé",
   "kaká",
   "ronaldinho",
   "hulk",
   "resenha fc"
  ],
  "comentario": "Qual nome te surpreendeu? 👇"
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
   4,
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
 "id": "rfc099"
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
