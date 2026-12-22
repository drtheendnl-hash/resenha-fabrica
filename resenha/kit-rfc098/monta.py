#!/usr/bin/env python3
"""Short rfc098 — TESTE do formato "quiz de 4 fotos" (estudo de 22/12/2026, edição neon).
Fontes (conferidas em 22/12/2026):
  - Pedro (Flamengo) e Kevin Viveros (Athletico-PR), 21 gols cada, artilheiros do Brasileirão 2026: CBF (https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/pedro-e-viveros-dividem-artilharia-do-brasileirao-2026); A Tarde (https://atarde.com.br/esportes/com-rene-na-lista-veja-como-terminou-a-artilharia-do-brasileirao-1411521).
  - Gabigol (Santos) e Kaio Jorge (Cruzeiro) entram só como alternativas do quiz, sem número na tela (A Tarde: 16 e 15 gols; 1 fonte, não usado).
  - Atenção: o assunto "dois artilheiros" já saiu no rfc049 (03/12). Aqui o formato é outro (quiz), mas a informação é a mesma: é um teste de formato.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem foi o artilheiro do Brasileirão de dois mil e vinte e seis? Você tem cinco segundos.",
 "Tempo! E tem pegadinha: foram dois.",
 "Pedro, do Flamengo, e Viveros, do Athletico, terminaram com vinte e um gols cada.",
 "Os dois dividiram a artilharia do campeonato."
]
CFG = {
 "escudos": [],
 "quando": "agora",
 "retratos": {
  "pe": {
   "materia": [
    "https://www.flashscore.com.br/noticias/pedro-redescobre-versao-mais-letal-e-assume-artilharia-do-brasileirao/tbAIoXPp/",
    "https://www.opovo.com.br/esportes/2026/11/29/flamengo-empata-com-coritiba-e-pedro-vira-artilheiro-do-brasileirao.html",
    "https://acritica.net/esportes/futebol/pedro-flamengo-artilharia-brasileirao-2026/"
   ],
   "exigir": [
    "pedro"
   ],
   "q": "Pedro Guilherme Flamengo"
  },
  "vi": {
   "materia": [
    "https://www.flashscore.com.br/noticias/futebol-brasileirao-betano-viveros-brilha-como-artilheiro-do-brasileirao-mas-fica-fora-da-copa-do-mundo/A16xdLVa/",
    "https://www.umdoisesportes.com.br/athletico/viveros-reassume-artilharia-brasileirao-2026/",
    "https://www.winsports.co/futbol-internacional/noticias/kevin-viveros-se-consagro-goleador-del-brasileirao-2026-483599"
   ],
   "exigir": [
    "viveros"
   ],
   "q": "Kevin Viveros"
  },
  "ga": {
   "materia": [
    "https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-gabigol-mira-zico-e-desafia-a-historia-do-santos/M7n1TG7M/",
    "https://abcdoabc.com.br/gabigol-alcanca-marca-historica-entre/",
    "https://www.lance.com.br/santos/protagonista-gabigol-amplia-marca-entra-novo-para-historia-santista.html"
   ],
   "exigir": [
    "gabigol"
   ],
   "q": "Gabriel Barbosa Gabigol"
  },
  "ka": {
   "materia": [
    "https://www.flashscore.com.br/noticias/kaio-jorge-chega-a-seis-gols-em-seis-jogos-e-marca-o-900-do-brasileirao-2026/nHbdNb4s/",
    "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-mineiro/cruzeiro/kaio-jorge-revive-melhor-versao-e-assume-artilharia-do-cruzeiro-no-brasileirao/",
    "https://br.soccerway.com/noticias/futebol-brasileirao-betano-cruzeiro-kaio-jorge-supera-arrascaeta-e-recupera-artilharia-isolada-do-brasileirao/GriBKgFF"
   ],
   "exigir": [
    "kaio jorge"
   ],
   "q": "Kaio Jorge Cruzeiro"
  }
 },
 "clipes": {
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
  "fala": "Você acertou de primeira? Comenta aí e segue o Resenha."
 },
 "publicar": {
  "titulo": "QUIZ: quem foi o artilheiro do Brasileirão 2026? ⏱️ #quiz",
  "descricao": "Quiz: Pedro (Flamengo) e Kevin Viveros (Athletico-PR) terminaram o Brasileirão 2026 empatados na artilharia, com 21 gols cada.\n\nVocê acertou? Comenta 👇\n\nFontes: CBF e A Tarde (artilharia final do Brasileirão 2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; fotos das matérias citadas (ilustrativas); clipe ilustrativo de banco.\n\n#quiz #brasileirao #pedro #viveros #shorts",
  "tags": [
   "quiz",
   "brasileirão 2026",
   "artilheiro",
   "pedro",
   "viveros",
   "resenha fc"
  ],
  "comentario": "Você acertou de primeira? 👇"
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
 "id": "rfc098"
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
