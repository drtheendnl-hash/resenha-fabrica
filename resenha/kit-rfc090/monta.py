#!/usr/bin/env python3
"""Short rfc090 — Brasileirão 2027: o que muda (Conselho Técnico da CBF, 18/12/2026).
Fontes (conferidas em 19/12/2026):
  - CBF, 'Conselho Técnico: CBF apresenta novidades do Brasileirão de 2027' (https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/conselho-tecnico-cbf-apresenta-novidades-do-brasileirao-de-2027); Metrópoles (https://www.metropoles.com/esportes/cbf-anuncia-serie-de-mudancas-para-o-campeonato-brasileiro-2027-confira); O Tempo 18/12 (https://www.otempo.com.br/sports/futebol-nacional/2026/12/18/confira-todas-as-mudancas-para-o-brasileirao-de-2027-aprovadas-pela-cbf); Central da Toca 18/12 (https://www.centraldatoca.com.br/campeonatos/brasileiro/2026/12/18/cruzeiro-de-olho-conselho-tecnico-na-cbf-referenda-5-novas-regras-do-brasileirao).
  - Início 27/01/2027 e fim 01/12/2027, pausa de 24/06 a 25/07 (Copa do Mundo Feminina): CBF, Metrópoles, Central da Toca.
  - Estrangeiros por súmula: 8 em 2027, 7 em 2028, 6 em 2029, 5 em 2030 (hoje 9): CBF, O Tempo, Metrópoles, Central da Toca.
  - Perda de 6 pontos em 2027 por atraso superior a 60 dias em parcela devida a credores do futebol (clubes, atletas, comissões); 9 pontos em 2028 por pedido de recuperação judicial: CBF, Metrópoles, Central da Toca, O Tempo.
  - VAR pode rever escanteio concedido por engano; impedimento semiautomático em todas as partidas: CBF, Metrópoles, Central da Toca, O Tempo.
  - Divergências anotadas: ESPN (15/12) dizia Lista A só acima de 23 anos; a CBF corrigiu (sem restrição de idade) — não entra no vídeo. O Tempo diz que o VAR no escanteio 'foi aprovado pela Fifa'; outras fontes não — o vídeo não diz. CBF diz '20 participantes' e lista 19 — não entra.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Brasileirão de dois mil e vinte e sete começa em vinte e sete de janeiro, com regra nova.",
 "Os estrangeiros por jogo caem de nove para oito e chegam a cinco em dois mil e trinta.",
 "Clube que atrasar mais de sessenta dias o pagamento de dívidas no futebol perde seis pontos.",
 "O VAR poderá rever escanteio dado por engano, e o impedimento semiautomático valerá em todos os jogos.",
 "A bola rola até primeiro de dezembro, com pausa em junho e julho pela Copa do Mundo Feminina."
]
CFG = {
 "id": "rfc090",
 "escudos": ["cor"],
 "quando": "2026-12-19T11:30:00-03:00",
 "retratos": {
   "a": {"materia": ["https://abcdoabc.com.br/reducao-dos-gringos-no-brasileirao-palmeiras-i/"]},
   "b": {"materia": ["https://www.dgabc.com.br/Noticia/4348265/brasileirao-tera-reducao-no-limite-de-jogadores-estrangeiros-a-partir-de-2027"]},
   "c": {"materia": ["https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/conselho-tecnico-cbf-apresenta-novidades-do-brasileirao-de-2027"]},
   "d": {"materia": ["https://www.otempo.com.br/sports/futebol-nacional/2026/12/18/confira-todas-as-mudancas-para-o-brasileirao-de-2027-aprovadas-pela-cbf"]},
   "e": {"materia": ["https://diariodonordeste.verdesmares.com.br/jogada/cbf-aprova-reducao-de-estrangeiros-e-mudancas-nos-horarios-do-brasileirao-a-partir-de-2027-1.3793069"]},
   "f": {"materia": ["https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-calendario-de-2027-tera-brasileirao-em-janeiro-e-paralisacao-para-a-copa-feminina-veja-datas/lYnYqvFE/"]}
 },
 "clipes": {},
 "cta": {"tipo": "todos", "fala": "Qual dessas regras vai mudar mais o jogo? Comenta e segue o canal."},
 "publicar": {
   "titulo": "Brasileirão 2027: o que muda nas regras ⚽ #brasileirao",
   "descricao": "A CBF apresentou no Conselho Técnico de 18/12 as novidades do Brasileirão de 2027: o campeonato começa em 27/01 e termina em 01/12, com pausa de 24/06 a 25/07 para a Copa do Mundo Feminina. O limite de estrangeiros por jogo cai de 9 para 8 em 2027 e chega a 5 em 2030. Clube que atrasar mais de 60 dias o pagamento de dívidas com credores do futebol perde 6 pontos em 2027 (9 pontos em 2028 por pedido de recuperação judicial). O VAR poderá rever escanteio dado por engano e o impedimento semiautomático valerá em todos os jogos.\n\nQual regra vai mudar mais o jogo? Comenta 👇\n\nFontes: CBF, Metrópoles, O Tempo e Central da Toca.\nFotos: A.B.C. do ABC, DGABC, CBF, O Tempo, Diário do Nordeste e Flashscore (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#brasileirao #cbf #futebol #shorts",
   "tags": ["brasileirão 2027", "cbf", "brasileirão", "regras", "resenha fc"],
   "comentario": "Qual regra vai mudar mais o jogo? 👇"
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
