#!/usr/bin/env python3
"""Short rfc066 — Resultado Palmeiras 2 x 1 Toluca, Copa Intercontinental (09/12/2026, Doha). Padrão de imagem real (08/12).
Fontes (conferidas em 09/12/2026, duas ou mais concordam):
  - Placar final 2 x 1, Jassim Bin Hamad Stadium (Doha), jogo único das quartas: Placar, DGABC, Nosso Palestra, Gazeta Esportiva, Jovem Pan.
  - Flaco López abre o placar aos 13' do 1º tempo, passe de Gustavo Gómez: Placar e DGABC.
  - Nicolás Castro empata aos 18' do 1º tempo: Placar e DGABC.
  - Ramón Sosa faz o gol da vitória no 2º tempo, com Andreas Pereira na jogada: Placar, DGABC, Gazeta, Jovem Pan.
    (Minuto divergente: Placar 81', Gazeta 35' e Jovem Pan 36' do 2º tempo; o vídeo não cita o minuto.)
  - Aos 87', Carlos Miguel defende chute de Helinho e o rebote de Gallardo sai pra fora: Placar.
  - Próximo jogo: Mamelodi Sundowns, sábado 12/12, 14h de Brasília (semifinal); o vencedor pega o PSG na final: DGABC, Placar, Nosso Palestra.
  - Fotos (ilustrativas, sem nomear pessoa pela foto): Placar, DGABC, Nosso Palestra, ABC do ABC, Tribuna de Jundiaí (Palmeiras); Flashscore e TUDN (Toluca).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O Palmeiras sofreu até o fim, mas está a um jogo da final da Copa Intercontinental.",
 "Foi dois a um no Toluca, em Doha. Flaco López abriu o placar aos treze minutos, com passe de Gustavo Gómez.",
 "Só que cinco minutos depois o Nicolás Castro empatou pro Toluca, e o jogo foi pro intervalo igual.",
 "No segundo tempo, o Toluca errou no meio-campo, Andreas Pereira achou o Ramón Sosa, e ele fez o gol da vitória.",
 "No fim, Carlos Miguel ainda defendeu o chute do Helinho. Agora é o Mamelodi Sundowns, sábado, às duas da tarde.",
]
CFG = {
 "id": "rfc066",
 "linhas": LINHAS,
 "escudos": ["pal"],
 "escudos_wiki": {"tol": "Deportivo Toluca F.C."},
 "quando": "agora",
 "retratos": {
  "res":    {"materia": ["https://placar.com.br/mundial-de-clubes/palmeiras-aproveita-erro-vence-o-toluca-e-avanca-na-copa-intercontinental/", "https://dgabc.com.br/Noticia/4373353/com-brilho-argentino-palmeiras-bate-toluca-e-avanca-no-intercontinental"], "exigir": ["palmeiras"]},
  "time":   {"materia": ["https://abcdoabc.com.br/palmeiras-rival-do-intercontinental-2026"], "exigir": ["palmeiras"]},
  "gol1":   {"materia": ["https://dgabc.com.br/Noticia/4373353/com-brilho-argentino-palmeiras-bate-toluca-e-avanca-no-intercontinental", "https://nossopalestra.com.br/noticias/mundial-de-clubes/palmeiras-vence-toluca-conquista-derbi-das-americas-e-mira-proxima-fase-do-intercontinental"], "exigir": ["palmeiras"]},
  "gol2":   {"materia": ["https://nossopalestra.com.br/noticias/mundial-de-clubes/palmeiras-vence-toluca-conquista-derbi-das-americas-e-mira-proxima-fase-do-intercontinental", "https://www.lance.com.br/palmeiras/palmeiras-x-toluca-siga-ao-vivo-o-derbi-das-americas.html"], "exigir": ["palmeiras"]},
  "prox":   {"materia": ["https://tribunadejundiai.com.br/mais/esportes/palmeiras-no-intercontinental-2026-veja-as-datas-e-adversarios/"], "exigir": ["palmeiras"]},
  "toluca": {"materia": ["https://www.flashscore.com.br/noticias/adversario-do-palmeiras-no-intercontinental-toluca-e-eliminado-do-campeonato-mexicano/pOM30jwR/"], "exigir": ["toluca"]},
  "toluca2": {"materia": ["https://www.tudn.com/futbol/liga-mx/toluca-no-se-va-contento-con-el-resultado-final-nico-castro-video", "https://www.clarosports.com/futbol/de-cruz-azul-al-psg-toluca-viaja-a-qatar-con-el-sueno-de-disputar-la-final-intercontinental/"], "exigir": ["toluca"]},
 },
 "clipes": {},
 "cta": {"tipo": "seguir", "fala": "Vai dar Palmeiras contra o PSG na final? Comenta o seu palpite e segue o canal."},
 "publicar": {
  "titulo": "Palmeiras vence o Toluca e está a um jogo da final 😮 #palmeiras",
  "descricao": "Copa Intercontinental: Palmeiras 2 x 1 Toluca, em Doha (09/12). Flaco López e Ramón Sosa marcaram pro Verdão; Nicolás Castro descontou pro Toluca. Próximo jogo: Mamelodi Sundowns, sábado (12/12), às 14h de Brasília, por uma vaga na final contra o PSG.\n\nVai dar Palmeiras na final? Deixa seu palpite 👇\n\nFontes: Placar, Diário do Grande ABC, Nosso Palestra, Gazeta Esportiva e Jovem Pan (09/12).\nFotos: Placar, Diário do Grande ABC, Nosso Palestra, ABC do ABC, Tribuna de Jundiaí, Flashscore e TUDN (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["palmeiras", "toluca", "copa intercontinental", "resenha fc"],
  "comentario": "Vai dar Palmeiras na final? Deixa seu palpite 👇",
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6],
             [1, 0.06, "pop", 0.45], [1, 0.7, "ding", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "impacto", 0.55],
             [3, 0.06, "pop", 0.45], [3, 0.7, "ding", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "impacto", 0.55],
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
