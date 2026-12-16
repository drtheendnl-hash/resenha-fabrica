#!/usr/bin/env python3
"""Short rfc085 — PSG 2 x 0 Mamelodi Sundowns, final da Copa Intercontinental (16/12/2026, Al Rayyan, jogo encerrado).
Fontes (conferidas em 16/12/2026):
  - Placar 2 x 0: Gazeta Esportiva, 365Scores, Jovem Pan, Foot Mercato, Chilevisión.
  - Gols: Ferran Torres 44' (Gazeta, Jovem Pan, Foot Mercato; assistência de Nuno Mendes: Jovem Pan, Foot Mercato); Ndjantou no fim do 2º tempo (Gazeta, Jovem Pan, 365Scores).
    Divergência: a 365Scores dá o 1º gol a Vitinha; vale Ferran Torres (4 fontes).
  - Marquinhos titular: Foot Mercato e A Bola. 2º título seguido: Gazeta, Chilevisión. 2025 contra o Flamengo nos pênaltis: Al Jazeera.
  - Mamelodi eliminou o Palmeiras nos pênaltis (rfc075).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O time que eliminou o Palmeiras não segurou o PSG.",
 "Ferran Torres abriu o placar no fim do primeiro tempo, com passe de Nuno Mendes.",
 "No fim do segundo, Ndjantou fez dois a zero e matou a final.",
 "Com Marquinhos na zaga, o PSG leva a Intercontinental pelo segundo ano seguido. No ano passado, a vítima foi o Flamengo."
]
CFG = {
 "id": "rfc085",
 "escudos": [
  "psg",
  "mam"
 ],
 "escudos_wiki": {
  "mam": "Mamelodi Sundowns F.C.",
  "psg": "Paris Saint-Germain F.C."
 },
 "quando": "agora",
 "retratos": {
  "acao": {
   "materia": [
    "https://www.chilevision.cl/chv-deportes/futbol-internacional/con-marcelo-allende-psg-derrota-a-mamelodi-sundonws-campeon-copa-intercontinental",
    "https://www.gazetaesportiva.com/times/paris-saint-germain/psg-confirma-favoritismo-bate-o-mamelodi-sundowns-e-conquista-bicampeonato-da-copa-intercontinental/"
   ],
   "exigir": [
    "psg"
   ]
  },
  "ferran": {
   "materia": [
    "https://www.abola.pt/futebol/jogo/psg-mamelodi-sundowns-12381921/liveblog",
    "https://www.mixvale.com.br/2026/12/16/psg-x-mamelodi-sundowns-ferran-torres-faz-1-a-0-na-intercontinental/"
   ],
   "exigir": [
    "psg"
   ]
  },
  "festa": {
   "materia": [
    "https://www.365scores.com/pt-br/news/magazine/psg-vence-mamelodi-sundowns-campeao-intercontinental/",
    "https://www.gazetaesportiva.com/times/paris-saint-germain/psg-confirma-favoritismo-bate-o-mamelodi-sundowns-e-conquista-bicampeonato-da-copa-intercontinental/"
   ],
   "exigir": [
    "psg"
   ]
  },
  "marq": {
   "materia": [
    "https://www.mixvale.com.br/2026/12/15/capitaes-posam-com-taca-antes-de-psg-x-mamelodi-sudowns-na-copa-intercontinental/"
   ],
   "exigir": [
    "marquinhos"
   ]
  }
 },
 "cta": {
  "tipo": "seguir",
  "fala": "O Palmeiras daria mais trabalho pro PSG? Comenta aí e segue o canal."
 },
 "publicar": {
  "titulo": "Quem tirou o Palmeiras não segurou o PSG 🏆 #psg #shorts",
  "descricao": "Final da Copa Intercontinental (16/12, Al Rayyan, Catar): PSG 2 x 0 Mamelodi Sundowns. Gols de Ferran Torres, com passe de Nuno Mendes, e de Quentin Ndjantou. É o segundo título seguido do PSG; em 2025, venceu o Flamengo nos pênaltis. O Sundowns tinha eliminado o Palmeiras.\n\nO Palmeiras daria mais trabalho? Comenta 👇\n\nFontes: Gazeta Esportiva, 365Scores, Jovem Pan, Foot Mercato, Chilevisión, A Bola, Mixvale.\nFotos: Chilevisión, A Bola, 365Scores (Getty Images) e Mixvale (foto dos capitães feita antes da final).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "psg",
   "mamelodi sundowns",
   "copa intercontinental",
   "palmeiras",
   "marquinhos",
   "resenha fc"
  ],
  "comentario": "O Palmeiras daria mais trabalho pro PSG? 👇"
 },
 "grade": "neutro",
 "clipes": {},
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
   0.5,
   "impacto",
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
   "ding",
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
   "ding",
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
