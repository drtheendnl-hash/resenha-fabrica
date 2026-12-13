#!/usr/bin/env python3
"""Short rfc078 — Málaga 0 x 6 Barcelona (LaLiga, 12/12/2026, jogo encerrado), dois gols de Gabriel Jesus.
Fontes (conferidas em 13/12/2026, duas ou mais concordam):
  - Placar 6 x 0 fora de casa, Jesus saiu do banco (entrou no lugar de Gordon) e fez dois: ESPN, Metrópoles, Lance.
  - Fermín dois, Raphinha de pênalti, Adeyemi: ESPN, Vavel, Lance.
  - Décima vitória seguida: ESPN, TSN.
  - Barcelona 48 pontos em 17 jogos, Real Madrid 37 em 16 (no sábado): ESPN, Metrópoles.
  - Fotos: Metrópoles, Vavel, Lance, TSN, Al Jazeera.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Gabriel Jesus saiu do banco e meteu dois gols pelo Barcelona.",
 "Foi no seis a zero em cima do Málaga, fora de casa, neste sábado.",
 "Fermín também fez dois, o Raphinha marcou de pênalti e o Adeyemi fechou.",
 "Foi a décima vitória seguida do time catalão na temporada.",
 "Com o resultado, abriu onze pontos na ponta, mas com um jogo a mais que o Real."
]
CFG = {
 "id": "rfc078",
 "escudos": [
  "bar"
 ],
 "escudos_wiki": {},
 "quando": "2026-12-13T19:30:00-03:00",
 "retratos": {
  "jesus": {"materia": ["https://www.metropoles.com/esportes/espanhol-barcelona-domina-goleia-malaga-e-abre-boa-vantagem-na-lideranca", "https://www.365scores.com/pt-br/news/magazine/raphinha-gabriel-jesus-barcelona-goleia-malaga-laliga/", "https://www.lance.com.br/fora-de-campo/europeus-reagem-a-atuacao-de-gabriel-jesus-em-malaga-x-barcelona-obrigado.html"], "exigir": ["barcelona", "gabriel jesus"]},
  "dupla": {"materia": ["https://www.vavel.com/br/futebol-internacional/2026/12/12/espanha/1283576-barcelona-goleia-o-malaga-e-segue-lider-isolado-de-laliga.html", "https://www.lance.com.br/fora-de-campo/europeus-reagem-a-atuacao-de-gabriel-jesus-em-malaga-x-barcelona-obrigado.html", "https://www.365scores.com/pt-br/news/magazine/raphinha-gabriel-jesus-barcelona-goleia-malaga-laliga/"], "exigir": ["barcelona"]},
  "raphinha": {
   "materia": [
    "https://www.lance.com.br/futebol-internacional/gabriel-jesus-brilha-barcelona-vence-malaga-e-abre-11-pontos-na-lideranca-da-la-liga.html"
   ],
   "exigir": [
    "raphinha"
   ]
  },
  "coracao": {
   "materia": [
    "https://www.tsn.ca/soccer/la-liga/article/jesus-scores-brace-as-barcelona-rout-malaga-for-10th-straight-win-n1-50745734/"
   ],
   "exigir": [
    "jesus"
   ]
  },
  "camisa": {
   "materia": [
    "https://www.aljazeera.com/sports/2026/12/12/barcelona-put-six-goals-past-winless-malaga-to-extend-la-liga-lead"
   ],
   "exigir": [
    "barcelona"
   ]
  }
 },
 "clipes": {},
 "cta": {
  "tipo": "seguir",
  "fala": "Gabriel Jesus tem que ser titular? Comenta e segue o canal."
 },
 "publicar": {
  "titulo": "Gabriel Jesus sai do banco e mete 2 pelo Barça 😳 #barcelona #shorts",
  "descricao": "LaLiga, sábado (12/12): Málaga 0 x 6 Barcelona. Gabriel Jesus saiu do banco e marcou duas vezes; Fermín López (2), Raphinha (pênalti) e Adeyemi completaram. Foi a décima vitória seguida do Barça, que abriu 11 pontos sobre o Real Madrid com um jogo a mais.\n\nGabriel Jesus tem que ser titular? Comenta 👇\n\nFontes: ESPN, Metrópoles, Lance!, Vavel e TSN.\nFotos: Metrópoles, Vavel, Lance!, TSN, 365Scores e Al Jazeera (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "gabriel jesus",
   "barcelona",
   "raphinha",
   "laliga",
   "málaga",
   "resenha fc"
  ],
  "comentario": "Gabriel Jesus tem que ser titular no Barça? 👇"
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
