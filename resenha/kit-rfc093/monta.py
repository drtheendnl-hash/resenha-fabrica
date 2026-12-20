#!/usr/bin/env python3
"""Short rfc093 — Raphinha faz dois gols em menos de seis minutos; Barcelona 3 x 0 Real Sociedad (sábado 19/12/2026, LaLiga).
Fontes (conferidas em 20/12/2026):
  - Terra 19/12 (https://www.terra.com.br/esportes/futebol/internacional/equipes/barcelona/barcelona-vence-real-sociedad-com-dois-gols-de-raphinha,915f45e2f10992c2f488cf39e83aedbbggmrf54p.html); TV Sim Brasil 19/12 (https://tvsimbrasil.com.br/brasil/esportes/noticia/2026/12/19/com-dois-gols-raphinha-barcelona-vence-um-menos); Boa Informação 19/12 (https://boainformacao.com.br/2026/12/raphinha-marca-dois-gols-na-vitoria-do-barcelona-sobre-a-real-sociedad/); Sopa Cultural (https://sopacultural.com/raphinha-barcelona-real-sociedad-3-0/, título); Brasileirão.com.br (títulos 'dois antes dos seis minutos'); Tribuna do Sertão 19/12 ('2 gols-relâmpago'); Lance 19/12.
  - 3 x 0 e dois gols de Raphinha: Terra, TV Sim, Boa. Dois gols em até ~5-6 min: Sopa, Brasileirão.com.br, Tribuna do Sertão.
  - 1º gol com menos de 1 min (30 a 34 s conforme a fonte): Terra, TV Sim, Boa, Fox. Só 'menos de um minuto' entra.
  - Expulsão de Gerard Martín no 1º tempo (minuto 37/38 diverge, não entra): Terra, TV Sim. Boa troca o autor (erro), não entra.
  - Cancelo no 2º tempo em passe de Raphinha: TV Sim e Boa.
  - NÃO usados: vantagem sobre o Real Madrid (o Real joga hoje 17h e o número muda), posição da Real Sociedad, minuto e tipo do 2º gol, 'título/vice' da Boa (erro).
  - Fotos: Terra (legenda: momento do 1º gol de Raphinha), Lance, Futbol Centroamérica, TV Sim (arquivo da Seleção, avisado no vídeo), MedioTiempo (CTA). Nome só sobre foto com legenda confirmada.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Raphinha fez dois gols em menos de seis minutos e o Barcelona venceu a Real Sociedad.",
 "O primeiro saiu com menos de um minuto de jogo.",
 "No primeiro tempo, o Barcelona ainda ficou com um a menos, depois da expulsão de Gerard Martín.",
 "Mesmo assim, fechou em três a zero, com gol de Cancelo no segundo tempo, em passe de Raphinha."
]
CFG = {
 "id": "rfc093",
 "escudos": [],
 "quando": "2026-12-20T19:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://www.terra.com.br/esportes/futebol/internacional/equipes/barcelona/barcelona-vence-real-sociedad-com-dois-gols-de-raphinha,915f45e2f10992c2f488cf39e83aedbbggmrf54p.html"
   ],
   "exigir": [
    "raphinha"
   ]
  },
  "b": {
   "materia": [
    "https://www.lance.com.br/futebol-internacional/veja-gols-em-barcelona-e-real-sociedad-pela-la-liga.html"
   ],
   "exigir": [
    "barcelona"
   ]
  },
  "c": {
   "materia": [
    "https://futbolcentroamerica.com/noticias/barcelona-goleo-3-0-real-sociedad-doblete-raphinha-joao-cancelo-expulsion-gerard-martin-liga-aKGMG7S78GZx",
    "https://101tvsevilla.es/el-barcelona-supera-a-la-real-sociedad-por-3-0-pese-a-jugar-una-hora-con-diez"
   ],
   "exigir": [
    "barcelona"
   ]
  },
  "d": {
   "materia": [
    "https://tvsimbrasil.com.br/brasil/esportes/noticia/2026/12/19/com-dois-gols-raphinha-barcelona-vence-um-menos"
   ],
   "exigir": [
    "raphinha"
   ]
  },
  "f": {
   "materia": [
    "https://www.mediotiempo.com/futbol/la-liga/resumen-partido-barcelona-vs-real-sociedad-laliga-2026"
   ],
   "exigir": [
    "barcelona"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "todos",
  "fala": "Foi o melhor jogo do Raphinha na temporada? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Raphinha faz 2 em 6 minutos e o Barça vence com 10 🔥 #raphinha",
  "descricao": "Raphinha marcou dois gols em menos de seis minutos e o Barcelona venceu a Real Sociedad por 3 x 0 no sábado (19/12), pela LaLiga. O primeiro saiu com menos de um minuto; no primeiro tempo, o Barça ficou com um a menos após a expulsão de Gerard Martín. Cancelo fez o terceiro no segundo tempo, em passe de Raphinha.\n\nFoi o melhor jogo do Raphinha na temporada? Comenta 👇\n\nFontes: Terra, TV Sim Brasil, Boa Informação, Sopa Cultural e Tribuna do Sertão.\nFotos: Terra, Lance, Futbol Centroamérica, TV Sim Brasil (arquivo da Seleção) e MedioTiempo (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#raphinha #barcelona #laliga #shorts",
  "tags": [
   "raphinha",
   "barcelona",
   "real sociedad",
   "laliga",
   "resenha fc"
  ],
  "comentario": "Foi o melhor jogo do Raphinha na temporada? 👇"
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
