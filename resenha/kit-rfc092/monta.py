#!/usr/bin/env python3
"""Short rfc092 — prévia: Arsenal x Manchester United (domingo 20/12/2026, 13h30 de Brasília, Emirates, Premier League).
Fontes (conferidas em 20/12/2026):
  - Sopa Cultural 19/12 (https://sopacultural.com/arsenal-manchester-united-domingo-onde-assistir/); Trivela 18/12 (https://trivela.com.br/onde-assistir/palpite-escalacoes-arsenal-x-man-united-20-12-2026/); Archynewsy 18/12 (https://www.archynewsy.com/arsenal-vs-manchester-united-premier-league-leaders-host-19th-placed-side-at-emirates-stadium/); Metrópoles 19/12 (https://www.metropoles.com/esportes/classico-entre-gigantes-movimenta-rodada-da-premier-league-veja-jogos); Brasil 247 20/12 (agenda).
  - Horário 13h30 Brasília: Sopa, Trivela, Metrópoles, Brasil 247 (Archynewsy diz 17h30 local, erro, não entra).
  - Arsenal 1º com 34 pontos; United 19º com 11 pontos: Sopa e Archynewsy.
  - United sem vencer fora na liga e derrota por 2 x 1 para o Palace: Trivela, Sopa, Archynewsy.
  - Brasileiros (Bruno Guimarães e Gabriel Magalhães no Arsenal, Andrey Santos no United; 'devem começar'): Trivela, Sopa, Archynewsy.
  - NÃO usados: vantagem do Arsenal (6 pts na Trivela de 18/12, 3 na Sopa de 19/12); desfalques do United; Casemiro (só fonte de temporada antiga).
  - Fotos: Yahoo Sports, Somos Fanáticos, Olhar Digital, No Ataque, Futbol Centroamérica (arquivo; sem nome de pessoa sobre foto).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Hoje, às treze e trinta, o líder Arsenal recebe o Manchester United.",
 "O Arsenal tem trinta e quatro pontos. O United tem onze e está em décimo nono.",
 "O United ainda não venceu fora de casa na Premier League e perdeu para o Crystal Palace na última rodada.",
 "Tem brasileiro dos dois lados: Bruno Guimarães e Gabriel Magalhães no Arsenal, Andrey Santos no United."
]
CFG = {
 "id": "rfc092",
 "escudos": [],
 "quando": "2026-12-20T11:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://sports.yahoo.com/soccer/articles/arsenal-vs-manchester-united-preview-195936070.html",
    "https://futbolcentroamerica.com/noticias/arsenal-vs-manchester-united-hora-posibles-alineaciones-y-donde-ver-en-vivo-por-la-premier-league-acxQj3l2NZqQ"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "b": {
   "materia": [
    "https://somosfanaticos.fans/br/futebol-europeu/arsenal-x-manchester-united-onde-assistir-ao-vivo",
    "https://trivela.com.br/onde-assistir/palpite-escalacoes-arsenal-x-man-united-20-12-2026/"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "c": {
   "materia": [
    "https://sports.yahoo.com/soccer/articles/match-preview-arsenal-vs-manchester-234125830.html"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "d": {
   "materia": [
    "https://olhardigital.com.br/2026/12/20/internet-e-redes-sociais/arsenal-x-manchester-united-onde-assistir-horario-e-escalacoes-do-jogo-da-premier-league"
   ],
   "exigir": [
    "arsenal"
   ]
  },
  "f": {
   "materia": [
    "https://noataque.com.br/futebol/campeonato-ingles/time/manchester-united/noticia/2026/12/20/em-qual-canal-vai-passar-arsenal-x-manchester-united-hoje-20-12"
   ],
   "exigir": [
    "arsenal"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Arsenal vence ou o United surpreende? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Arsenal x Man United hoje: líder contra o 19º ⚽ #arsenal",
  "descricao": "Hoje, às 13h30 (Brasília), o líder Arsenal recebe o Manchester United no Emirates, pela Premier League. O Arsenal tem 34 pontos; o United, 11 e está em 19º, e ainda não venceu fora de casa na liga. Bruno Guimarães e Gabriel Magalhães devem começar pelo Arsenal; Andrey Santos, pelo United.\n\nQuem leva? Comenta 👇\n\nFontes: Sopa Cultural, Trivela, Archynewsy e Metrópoles.\nFotos: Yahoo Sports, Futbol Centroamérica, Somos Fanáticos, Olhar Digital e No Ataque (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#arsenal #manchesterunited #premierleague #shorts",
  "tags": [
   "arsenal",
   "manchester united",
   "premier league",
   "bruno guimarães",
   "resenha fc"
  ],
  "comentario": "Quem leva? 👇"
 },
 "grade": "vermelho",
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
