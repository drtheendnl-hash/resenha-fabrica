#!/usr/bin/env python3
"""Short rfc091 — Jefté (Palmeiras) condenado a 2 anos de suspensão por doping (TJD-AD, 18/12/2026).
Fontes (conferidas em 19/12/2026):
  - Lance 18/12 18h57 (https://www.lance.com.br/palmeiras/jefte-do-palmeiras-e-condenado-por-doping-e-recebe-suspensao-de-dois-anos.html); Gazeta Esportiva 18/12 (https://www.gazetaesportiva.com/times/palmeiras/jefte-do-palmeiras-e-condenado-a-dois-anos-de-suspensao-por-doping/); Sportbuzz 18/12 (https://sportbuzz.com.br/futebol/2026/12/18/jefte-do-palmeiras-e-suspenso-por-dois-anos-apos-caso-de-doping/); Nosso Palestra 18/12 (https://nossopalestra.com.br/noticias/jefte-do-palmeiras-e-condenado-a-dois-anos-de-suspensao-por-doping/); TMC 18/12 (https://tmc.com.br/esporte/jefte-do-palmeiras-e-condenado-a-dois-anos-de-suspensao-por-doping/); Sopa Cultural 18/12 (https://sopacultural.com/jefte-palmeiras-suspensao-dois-anos-doping-tjd-ad/).
  - Decisão do TJD-AD (Pleno) na sexta 18/12, pena de dois anos: todas.
  - Furosemida (diurético proibido pela WADA); afastado preventivamente desde 8/10 (Gazeta) / 'desde outubro' (Lance); contrato suspenso, sem salário: Lance, TMC.
  - Defesa alega contaminação (massagista, chá/líquido); cabe recurso ao CAS: Gazeta, TMC ('deve recorrer').
  - Divergências anotadas: natureza da substância ingerida (Lance 'líquido', Gazeta/Sopa 'chá') — o vídeo diz só 'contaminação'; Lance diz que o clube ficou insatisfeito, Gazeta diz que só acompanha — não entra; início do exame (Gazeta 'início de agosto') só uma fonte — não entra; data de retorno: nenhuma fonte — não entra.
  - Identidade das fotos: cada foto exige 'jefté/jefte' na legenda/título; conferidas visualmente (mesmo homem nas fotos do Lance, TMC e Lance-outubro).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O lateral Jefté, do Palmeiras, foi condenado a dois anos de suspensão por doping.",
 "A decisão saiu na sexta-feira, no Tribunal de Justiça Desportiva Antidopagem.",
 "Ele testou positivo para furosemida, um diurético proibido, e está afastado desde outubro, sem salário.",
 "A defesa fala em contaminação e ainda pode recorrer à Corte Arbitral do Esporte, na Suíça."
]
CFG = {
 "id": "rfc091",
 "escudos": ["cor"],
 "quando": "2026-12-19T19:30:00-03:00",
 "retratos": {
   "a": {"materia": ["https://www.lance.com.br/palmeiras/jefte-do-palmeiras-e-condenado-por-doping-e-recebe-suspensao-de-dois-anos.html"], "exigir": ["jefté", "jefte"]},
   "b": {"materia": ["https://tmc.com.br/esporte/jefte-do-palmeiras-e-condenado-a-dois-anos-de-suspensao-por-doping/"], "exigir": ["jefté", "jefte"]},
   "c": {"materia": ["https://www.lance.com.br/palmeiras/jefte-testa-positivo-em-antidoping-e-e-afastado-do-palmeiras.html"], "exigir": ["jefté", "jefte"]},
   "d": {"materia": ["https://boca.com.br/esportes/jefte-lateral-do-palmeiras-suspenso-provisorio-por-doping"], "exigir": ["jefté", "jefte"]},
   "f": {"materia": ["https://abcdoabc.com.br/palmeiras-perde-jefte-em-exame-antidoping"], "exigir": ["jefté", "jefte"]}
 },
 "clipes": {},
 "cta": {"tipo": "todos", "fala": "Dois anos de suspensão é pena justa? Comenta e segue o canal."},
 "publicar": {
   "titulo": "Jefté, do Palmeiras, é suspenso por 2 anos por doping 🚨 #palmeiras",
   "descricao": "O lateral Jefté, do Palmeiras, foi condenado a dois anos de suspensão por doping pelo Pleno do Tribunal de Justiça Desportiva Antidopagem (TJD-AD) na sexta-feira (18/12), segundo Lance, Gazeta Esportiva, Sportbuzz, Nosso Palestra e TMC. Ele testou positivo para furosemida, diurético proibido, e está afastado desde outubro, com contrato suspenso e sem salário. A defesa fala em contaminação e ainda pode recorrer à Corte Arbitral do Esporte (CAS), na Suíça.\n\nDois anos de suspensão é pena justa? Comenta 👇\n\nFontes: Lance, Gazeta Esportiva, Sportbuzz, Nosso Palestra e TMC.\nFotos: Lance, TMC, Boca e ABC do ABC (imagens ilustrativas, de arquivo).\nRoteiro e narração com apoio de IA; gráficos gerados por código.\n\n#palmeiras #jefte #doping #shorts",
   "tags": ["jefté", "palmeiras", "doping", "suspensão", "resenha fc"],
   "comentario": "Dois anos de suspensão é pena justa? 👇"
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
