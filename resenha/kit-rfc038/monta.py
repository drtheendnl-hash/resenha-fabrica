#!/usr/bin/env python3
"""Short rfc038 — Curiosidade: Rogério Ceni, o goleiro com mais gols da história.
Motor v3 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc038/monta.py <etapa>

Fontes (conferidas em 23/11/2026):
- https://en.wikipedia.org/wiki/List_of_goals_scored_by_Rog%C3%A9rio_Ceni
- https://www.guinnessworldrecords.com/world-records/most-goals-scored-by-a-goalkeeper
- https://www.lance.com.br/lancepedia/a-historia-de-rogerio-ceni-no-sao-paulo.html
- https://placar.com.br/placar/os-recordes-do-rogerio-ceni-que-sao-impensaveis
Observação do revisor: Total: 131 (Wikipédia, Lance, Placar) x 129 (Guinness e IFFHS). A fala cita os dois números. 69 de pênalti; o resto quase todo de falta (61 ou 62, as fontes variam).
"""
import pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit  # noqa: E402

CFG = {
 "id": "rfc038",
 "linhas": [
  "Um goleiro fez mais de cem gols. E não foi pouco, não.",
  "Rogério Ceni marcou cento e trinta e um gols na carreira, segundo a contagem mais usada.",
  "Sessenta e nove foram de pênalti, e quase todo o resto foi de falta.",
  "O Guinness registra cento e vinte e nove, porque as contagens variam.",
  "De um jeito ou de outro, ele é o goleiro com mais gols da história.",
  "Teve batedor melhor que o Ceni? Comenta."
 ],
 "escudos": [],
 "grade": "neutro",
 "corte": 2.3,
 "quando": "2026-11-30T14:50:00-03:00",
 "clipes": {
  "0": {
   "buscas": [
    {
     "q": "goalkeeper",
     "exigir": [
      "goalkeeper",
      "keeper"
     ]
    }
   ],
   "reserva": ["mixkit:gol", "mixkit:jogo"]
  }
 },
 "efeitos": [
  [
   0,
   0.02,
   "vineboom",
   0.5
  ],
  [
   0,
   0.4,
   "pop",
   0.5
  ],
  [
   0,
   0.7,
   "impacto",
   0.6
  ],
  [
   1,
   0.06,
   "pop",
   0.45
  ],
  [
   1,
   0.3,
   "tictac",
   0.4
  ],
  [
   1,
   0.62,
   "impacto",
   0.85
  ],
  [
   1,
   0.64,
   "torcida",
   0.7
  ],
  [
   2,
   0.06,
   "pop",
   0.45
  ],
  [
   2,
   0.3,
   "impacto",
   0.6
  ],
  [
   2,
   0.6,
   "impacto",
   0.6
  ],
  [
   3,
   0.06,
   "camera",
   0.45
  ],
  [
   3,
   0.45,
   "ding",
   0.5
  ],
  [
   4,
   0.06,
   "pop",
   0.45
  ],
  [
   4,
   0.4,
   "pausa",
   0.25
  ],
  [
   4,
   0.46,
   "impacto",
   0.9
  ],
  [
   4,
   0.48,
   "torcida",
   0.7
  ],
  [
   5,
   0.06,
   "pop",
   0.45
  ],
  [
   5,
   0.82,
   "ding",
   0.45
  ]
 ],
 "publicar": {
  "titulo": "O GOLEIRO que fez 131 GOLS 🧤⚽🤯 #rogerioceni #curiosidades",
  "descricao": "Rogério Ceni é o goleiro com mais gols da história. Pela contagem mais usada, foram 131 gols na carreira: 69 de pênalti e quase todo o resto de falta. O Guinness registra 129 (as contagens variam).\n\nComenta: teve batedor melhor que o Ceni? 👇\n\nFontes: Guinness World Records, Wikipédia (lista de gols de Rogério Ceni), Lance e Placar.\n\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.",
  "tags": [
   "rogério ceni",
   "goleiro artilheiro",
   "são paulo",
   "curiosidades do futebol",
   "recorde",
   "guinness",
   "resenha fc"
  ],
  "comentario": "Teve batedor melhor que o Ceni? 🎯\nComenta!"
 }
}

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
