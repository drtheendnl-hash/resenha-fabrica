#!/usr/bin/env python3
"""Short rfc095 — Santos anuncia a renovação de Neymar até 31/12/2027 (segunda 21/12/2026).
Fontes (conferidas em 22/12/2026):
  - TV Sim Brasil 21/12 (https://tvsimbrasil.com.br/sp/santos/esportes/noticia/2026/12/21/santos-anuncia-renovacao-contrato-neymar); SBT News 21/12 (https://sbtnews.sbt.com.br/noticia/esportes/neymar-renova-com-o-santos-ate-dezembro-de-2027); Portal Área VIP (https://www.areavip.com.br/noticias/futebol/neymar-renova-contrato-com-o-santos-e-fica-no-time-ate-o-final-de-2027/); Informativo Cidade (https://informativocidade.com.br/cidades/neymar-renova-com-o-santos/); Gazeta Brasil (https://gazetabrasil.com.br/esportes/2026/12/22/neymar-renova-com-o-santos-por-mais-uma-temporada/).
  - Anúncio do clube na segunda (21/12), até 31/12/2027: TV Sim, Área VIP, Informativo, Gazeta Brasil (SBT erra o dia da semana, não entra).
  - 'O Príncipe da Vila segue em casa': TV Sim e Gazeta Brasil.
  - 162 gols em 291 jogos na passagem atual: TV Sim, Área VIP, Informativo. Nono maior artilheiro: Área VIP e Informativo.
  - Libertadores 2027: TV Sim, SBT, Informativo.
  - NÃO usados (divergem ou 1 fonte): números de 2026 (31 jogos e 12 gols x 33 jogos e 22 participações), salário, preliminares da Libertadores, menção ao pai.
  - Fotos: Área VIP, Gazeta Brasil, Informativo Cidade, TV Sim (vista do estádio), SBT (arte do clube). Nome só com legenda/título confirmando.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Neymar na Libertadores pelo Santos? Ele renovou até o fim de dois mil e vinte e sete.",
 "O anúncio saiu na segunda-feira: o Príncipe da Vila segue em casa.",
 "Nesta segunda passagem, são cento e sessenta e dois gols em duzentos e noventa e um jogos. É o nono maior artilheiro do clube.",
 "E o Santos volta à Libertadores em dois mil e vinte e sete."
]
CFG = {
 "id": "rfc095",
 "escudos": [],
 "quando": "2026-12-22T19:30:00-03:00",
 "retratos": {
  "a": {
   "materia": [
    "https://www.areavip.com.br/noticias/futebol/neymar-renova-contrato-com-o-santos-e-fica-no-time-ate-o-final-de-2027/"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "b": {
   "materia": [
    "https://gazetabrasil.com.br/esportes/2026/12/22/neymar-renova-com-o-santos-por-mais-uma-temporada/"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "c": {
   "materia": [
    "https://informativocidade.com.br/cidades/neymar-renova-com-o-santos/"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "d": {
   "materia": [
    "https://tvsimbrasil.com.br/sp/santos/esportes/noticia/2026/12/21/santos-anuncia-renovacao-contrato-neymar"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "f": {
   "materia": [
    "https://sbtnews.sbt.com.br/noticia/esportes/neymar-renova-com-o-santos-ate-dezembro-de-2027"
   ],
   "exigir": [
    "neymar"
   ]
  }
 },
 "clipes": {"1": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball kick slow motion", "exigir": ["ball", "soccer", "football"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}},
 "cta": {
  "tipo": "todos",
  "fala": "Neymar ainda é o craque do Santos? Comenta aí e segue o Resenha."
 },
 "publicar": {
  "titulo": "Neymar fica no Santos até o fim de 2027 ✍️ #neymar #santos",
  "descricao": "O Santos anunciou na segunda (21/12) a renovação de Neymar até 31/12/2027. Na segunda passagem pelo clube, são 162 gols em 291 jogos, e o Santos volta à Libertadores em 2027.\n\nNeymar ainda é o craque do Santos? Comenta 👇\n\nFontes: TV Sim Brasil, SBT News, Portal Área VIP, Informativo Cidade e Gazeta Brasil.\nFotos: Área VIP, Gazeta Brasil, Informativo Cidade, TV Sim Brasil e SBT News (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#neymar #santos #libertadores #shorts",
  "tags": [
   "neymar",
   "santos",
   "libertadores",
   "resenha fc"
  ],
  "comentario": "Neymar ainda é o craque do Santos? 👇"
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
