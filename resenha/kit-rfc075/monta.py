#!/usr/bin/env python3
"""Short rfc075 — Palmeiras 0 x 0 Mamelodi Sundowns (4 x 5 pên.), Copa Intercontinental (12/12/2026, Doha).
Fontes (conferidas em 12/12/2026, jogo encerrado, duas ou mais concordam):
  - 0 x 0 no tempo normal e na prorrogação, Mamelodi 5 x 4 nos pênaltis: 365scores, Placar, SBT News, Flashscore, Tribuna de Jundiaí.
  - Ronwen Williams defendeu as cobranças de Gustavo Gómez e Felipe Anderson; Carlos Miguel defendeu a de Arthur Sales: 365scores, SBT News, O Curioso do Futebol.
  - Gol de Sosa anulado por impedimento de Flaco López: A Bola, Jovem Pan.
  - Bolas na trave de Giay e Maurício: 365scores, Tribuna de Jundiaí.
  - Final Mamelodi x PSG, quarta 16/12, 13h de Brasília: Jovem Pan, SBT News, Guaíra News.
  - Fotos: TMC (Reuters), SBT News (Divulgação/Fifa), Lance, Placar, Tribuna de Jundiaí, Jovem Pan.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Cento e vinte minutos sem gol, e o sonho do Palmeiras parou nas mãos de um goleiro.",
 "Teve gol do Sosa anulado por impedimento, e bola na trave do Giay e do Maurício.",
 "Zero a zero com o Mamelodi Sundowns, em Doha. E aí vieram os pênaltis.",
 "Ronwen Williams pegou as cobranças do Gustavo Gómez e do Felipe Anderson.",
 "Carlos Miguel até defendeu uma, mas deu cinco a quatro. Quem encara o PSG na final é o Mamelodi, quarta, à uma da tarde.",
]
CFG = {
 "id": "rfc075",
 "linhas": LINHAS,
 "escudos": ["pal"],
 "escudos_wiki": {"mam": "Mamelodi Sundowns F.C.", "psg": "Paris Saint-Germain F.C."},
 "quando": "agora",
 "retratos": {
  "penalti": {"materia": ["https://tmc.com.br/esporte/palmeiras-sucumbe-a-goleiro-do-mamelodi-e-e-eliminado-do-mundial/"], "exigir": ["mamelodi"]},
  "jogo":    {"materia": ["https://sbtnews.sbt.com.br/noticia/esportes/palmeiras-eliminado-mamelodi-sundowns-penaltis"], "exigir": ["palmeiras"]},
  "sosa":    {"materia": ["https://www.lance.com.br/palmeiras/palmeiras-x-mamelodi-siga-ao-vivo-ao-duelo-pela-copa-intercontinental.html"], "exigir": ["sosa", "palmeiras"]},
  "chance":  {"materia": ["https://www.lance.com.br/fora-de-campo/gol-perdido-em-palmeiras-x-mamelodi-no-intercontinental-repercute-piada.html"], "exigir": ["palmeiras"]},
  "placar":  {"materia": ["https://placar.com.br/placar/mamelodi-sundowns-supera-palmeiras-nos-penaltis-e-avanca-na-copa-intercontinental/"], "exigir": ["palmeiras"]},
  "queda":   {"materia": ["https://tribunadejundiai.com.br/mais/esportes/palmeiras-perde-chances-e-cai-nos-penaltis-para-o-mamelodi-no-intercontinental/", "https://jovempan.com.br/esportes/futebol/palmeiras/palmeiras-desperdica-chances-cai-nos-penaltis-e-adia-mais-uma-vez-o-sonho-do-mundial/"], "exigir": ["palmeiras"]},
 },
 "clipes": {},
 "cta": {"tipo": "seguir", "fala": "Faltou pontaria ou frieza? Comenta aí e segue o canal."},
 "publicar": {
  "titulo": "Palmeiras FORA: o goleiro que parou o Verdão 😳 #palmeiras #shorts",
  "descricao": "Copa Intercontinental, em Doha (12/12): Palmeiras 0 x 0 Mamelodi Sundowns, com 5 x 4 para o Mamelodi nos pênaltis. Ronwen Williams defendeu as cobranças de Gustavo Gómez e Felipe Anderson. O Mamelodi encara o PSG na final, quarta (16/12), às 13h de Brasília.\n\nFaltou pontaria ou frieza? Comenta 👇\n\nFontes: 365scores, Placar, SBT News, Jovem Pan, A Bola e Tribuna de Jundiaí (12/12).\nFotos: TMC (Reuters), SBT News (Divulgação/Fifa), Lance, Placar, Tribuna de Jundiaí e Jovem Pan (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["palmeiras", "mamelodi sundowns", "copa intercontinental", "pênaltis", "resenha fc"],
  "comentario": "Faltou pontaria ou frieza? Comenta 👇",
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.02, "impacto", 0.6], [0, 0.4, "pop", 0.5], [0, 1.2, "coracao", 0.55],
             [1, 0.06, "pop", 0.45], [1, 0.7, "ooh", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "impacto", 0.55],
             [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55],
             [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]],
}

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
