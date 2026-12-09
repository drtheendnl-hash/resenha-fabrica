#!/usr/bin/env python3
"""Short rfc067 — meme do Palmeiras 2 x 1 Toluca, Copa Intercontinental (09/12/2026, Doha).
Fontes do resultado (mesmas do rfc066, conferidas em 09/12/2026): Placar, DGABC, Nosso Palestra, Gazeta Esportiva, Jovem Pan.
  - 2 x 1, Flaco López abre, Nicolás Castro empata, Ramón Sosa faz o da vitória; próximo: Mamelodi Sundowns, sáb 12/12, 14h.
Material do Jonatan (Drive): melhores momentos do jogo (ge) — risco aceito por ele (pedido de 09/12/2026).
Áudios (pasta MODELOS VIDEOS MEMES, escolhidos pelo Jonatan; risco dele): "Esse dia foi LOUCO 27", "Esse dia foi LOUCO pt18" e "Ruindade ou Esquema de Aposta", MISTURADOS.
Novidades do motor: várias trilhas no mesmo vídeo (audio.clipes[].arq) e quadro congelado durante a fala (segmento "congela").
Motor: resenha/motor3/meme.py. Uso (resenha-meme.yml): monta.py <meme|pacote>

A linha do tempo é montada por 'batidas' (segmento + fala), então mudar a duração de uma batida desloca tudo o que vem depois.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit  # noqa: E402

L27 = "Esse dia foi LOUCO 27"
P18 = "Esse dia foi LOUCO! 😳 pt18"
RUI = "Ruindade ou Esquema de Aposta"


def kf(*pts):
    return [list(p) for p in pts]


# (nome, tipo, fonte, duração, câmera) — tipo "v" = trecho do vídeo (ini = início na fonte); "f" = quadro congelado (ini = instante da fonte)
BAT = [
    ("lance",    "v", 4.0,   1.6, dict(pan=kf((0, .60), (1.6, .64)), tilt=kf((0, .45), (1.6, .45)), zoom=kf((0, 1.1), (1.6, 1.2)))),
    ("gol1",     "v", 14.5,  2.6, dict(pan=kf((0, .55), (1.3, .60), (2.6, .64)), tilt=kf((0, .5), (2.6, .5)), zoom=kf((0, 1.1), (2.6, 1.3)))),
    ("flaco",    "v", 19.4,  2.2, dict(pan=kf((0, .55), (2.2, .52)), tilt=kf((0, .5), (2.2, .5)), zoom=kf((0, 1.0), (2.2, 1.15)))),
    ("sentado",  "f", 23.0,  1.9, dict(pan=kf((0, .56), (1.9, .56)), tilt=kf((0, .38), (1.9, .38)), zoom=kf((0, 1.0), (1.9, 1.3)))),
    ("gol2",     "v", 41.6,  2.9, dict(pan=kf((0, .45), (1.7, .43), (2.9, .45)), tilt=kf((0, .5), (2.9, .5)), zoom=kf((0, 1.15), (2.9, 1.3)))),
    ("toluca",   "v", 47.25, 2.0, dict(pan=kf((0, .62), (2.0, .56)), tilt=kf((0, .5), (2.0, .5)), zoom=kf((0, 1.0), (2.0, 1.15)))),
    ("mergulho", "v", 62.55, 0.9, dict(pan=kf((0, .45), (0.9, .47)), tilt=kf((0, .55), (0.9, .55)), zoom=kf((0, 1.1), (0.9, 1.2)))),
    ("robao",    "f", 63.5,  1.1, dict(pan=kf((0, .54), (1.1, .54)), tilt=kf((0, .5), (1.1, .5)), zoom=kf((0, 1.1), (1.1, 1.35)))),
    ("gol3",     "v", 147.3, 1.5, dict(pan=kf((0, .47), (1.5, .42)), tilt=kf((0, .5), (1.5, .5)), zoom=kf((0, 1.2), (1.5, 1.3)))),
    ("sosa",     "v", 148.9, 4.0, dict(pan=kf((0, .52), (1.5, .55), (2.6, .42), (4.0, .45)), tilt=kf((0, .5), (1.5, .5), (2.6, .55), (4.0, .55)), zoom=kf((0, 1.0), (1.5, 1.1), (2.6, 1.15), (4.0, 1.1)))),
    ("braco",    "f", 155.45, 1.85, dict(pan=kf((0, .55), (1.85, .55)), tilt=kf((0, .42), (1.85, .42)), zoom=kf((0, 1.1), (1.85, 1.4)))),
    ("area",     "v", 183.45, 0.8, dict(pan=kf((0, .70), (0.8, .70)), tilt=kf((0, .45), (0.8, .45)), zoom=kf((0, 1.2), (0.8, 1.25)))),
    ("rede",     "f", 186.3, 1.7, dict(pan=kf((0, .72), (1.7, .74)), tilt=kf((0, .55), (1.7, .55)), zoom=kf((0, 1.05), (1.7, 1.3)))),
    ("abraco",   "v", 229.4, 1.6, dict(pan=kf((0, .60), (1.6, .62)), tilt=kf((0, .45), (1.6, .45)), zoom=kf((0, 1.0), (1.6, 1.15)))),
    ("torcida",  "v", 231.9, 1.1, dict(pan=kf((0, .50), (1.1, .50)), tilt=kf((0, .5), (1.1, .5)), zoom=kf((0, 1.0), (1.1, 1.0)))),
]
IDX = {b[0]: i for i, b in enumerate(BAT)}
INI = {}
_t = 0.0
for nome, *_r, dur_, _c in BAT:
    INI[nome] = round(_t, 3); _t += dur_
CORPO = round(_t, 3)

segmentos = []
for nome, tipo, fonte, dur_, cam in BAT:
    s = dict(saida=dur_, **cam)
    if tipo == "f":
        s["congela"] = fonte
        s["ini"] = fonte; s["dur"] = dur_
    else:
        s["ini"] = fonte; s["dur"] = dur_
    segmentos.append(s)

# falas: (batida, deslocamento, trilha, de, ate, ganho) — o trecho da trilha [de, ate] começa em INI[batida] + deslocamento
FALAS = [
    ("lance",    0.10, L27, 0.00, 2.95, 1.0),
    ("flaco",    0.10, P18, 15.55, 17.00, 1.0),
    ("sentado",  0.00, L27, 6.75, 8.65, 1.0),
    ("gol2",     1.85, P18, 3.20, 4.25, 1.0),
    ("toluca",   0.35, L27, 8.70, 11.00, 1.0),
    ("mergulho", 0.50, P18, 7.50, 9.05, 1.0),
    ("gol3",     0.00, RUI, 10.10, 13.00, 1.0),
    ("sosa",     1.30, RUI, 15.90, 17.50, 1.0),
    ("braco",   -0.10, L27, 17.50, 19.32, 1.0),
    ("rede",     0.00, P18, 12.65, 13.90, 1.0),
    ("abraco",   0.00, L27, 19.36, 20.95, 1.0),
]
clipes = [dict(arq=a, de=de, ate=ate, t=round(INI[b] + off, 3), g=g) for b, off, a, de, ate, g in FALAS]

# palavras na hora em que a trilha as fala (tempo da trilha original)
LEG = [
    (0.00, 0.48, "o bagulho aqui", 112, L27), (0.48, 0.66, "é da", 112, L27), (0.66, 1.24, "LAPADA!", 130, L27),
    (1.34, 1.76, "peraí, amigo", 108, L27), (2.08, 2.45, "não é pra", 112, L27), (2.45, 2.95, "BICUDA!", 130, L27),
    (15.68, 16.2, "hoje é", 118, P18), (16.28, 16.95, "SEXTA!", 135, P18),
    (6.84, 7.85, "você é maluco?", 108, L27), (7.9, 8.2, "NÃO É", 125, L27), (8.2, 8.62, "ASSIM, NÃO!", 112, L27),
    (3.30, 3.86, "ih,", 125, P18), (3.86, 4.22, "DEUS!", 140, P18),
    (8.82, 9.2, "esse bicho", 112, L27), (9.2, 9.62, "tá de", 112, L27), (9.62, 9.92, "ele tá de", 108, L27),
    (9.92, 10.42, "BRINCADEIRA", 100, L27), (10.42, 10.92, "comigo, véi", 108, L27),
    (7.62, 8.2, "como é, amigo?", 104, P18), (8.24, 8.56, "você é um", 112, P18), (8.56, 9.04, "ROBÃO!", 140, P18),
    (11.3, 11.75, "GOOOL!", 170, RUI), (12.15, 12.9, "BURRÃO!", 130, RUI),
    (16.1, 16.92, "GANHAMOS!", 125, RUI), (16.96, 17.45, "GANHAMOS!", 125, RUI),
    (17.60, 18.35, "bateu no vento", 104, L27), (18.38, 18.65, "eu juro", 112, L27), (18.65, 19.1, "por DEUS", 118, L27), (19.1, 19.3, "MANO!", 125, L27),
    (12.82, 13.74, "EU TENTEI!", 135, P18),
    (19.42, 20.1, "não pisa pé não", 100, L27), (20.1, 20.34, "amigo", 112, L27), (20.34, 20.9, "É SACANAGEM!", 100, L27),
]
# altura da legenda por trecho da trilha (meio da imagem, junto do jogador, como nos modelos); rosto grande -> mais embaixo
def y_leg(arq, a):
    if arq == L27:
        if a < 3: return 1020          # lance / gol do Flaco (plano aberto)
        if a < 9: return 1240          # sentado (costas) -> número da camisa
        if a < 11: return 1260         # reação do Toluca
        if a < 19.3: return 1280       # jogador de braços abertos
        return 1300                    # abraço
    if arq == P18:
        if a < 5: return 1040          # gol do Toluca (plano aberto)
        if a < 10: return 1080         # goleiro / robô
        if a < 14: return 1330         # rosto na rede
        return 1150                    # festa do Flaco
    return 1180                        # Ruindade: Sosa
legendas_trilha = [[a, b, txt, tam, y_leg(arq, a), arq] for a, b, txt, tam, arq in LEG]

# lances do placar: instante de saída em que a bola entra
GOL1 = round(INI["gol1"] + (15.85 - 14.5), 2)
GOL2 = round(INI["gol2"] + (43.35 - 41.6), 2)
GOL3 = round(INI["gol3"] + (148.45 - 147.3), 2)
sfx = [{"tipo": "pancada", "t": GOL1, "g": 0.6}, {"tipo": "torcida", "t": GOL1 + .1, "g": 0.4},
       {"tipo": "pancada", "t": GOL2, "g": 0.5}, {"tipo": "torcida", "t": GOL2 + .1, "g": 0.25},
       {"tipo": "pancada", "t": GOL3, "g": 0.6}, {"tipo": "torcida", "t": GOL3 + .1, "g": 0.4},
       {"tipo": "torcida", "t": INI["torcida"], "g": 0.3}]
emojis = [[INI["robao"] + .35, INI["robao"] + 1.1, "🤖", 540, 560, 300],
          [INI["braco"] + .3, INI["braco"] + 1.5, "🤦", 230, 620, 240],
          [INI["rede"] + .3, INI["rede"] + 1.5, "🥲", 850, 560, 240]]

MEME = {
    "id": "rfc067", "video": "PALMEIRAS 2 X 1 TOLUCA", "cortes_ate": 260, "marca": "@resenhafc",
    "fonte_credito": "Copa Intercontinental 2026, melhores momentos (ge)", "tela": "cheia", "marca_y": 1640,
    "placar": {"esq": "pal", "dir": "tol", "wiki": {"tol": "Deportivo Toluca F.C."},
               "estados": [[0, "0 x 0"], [GOL1, "1 x 0"], [GOL2, "1 x 1"], [GOL3, "2 x 1"]]},
    "segmentos": segmentos,
    "audio": {"clipes": clipes, "ambiente": 0.0, "ganho": 1.0},
    "legendas_trilha": legendas_trilha, "legendas": [], "sfx": sfx, "emojis": emojis,
    "cta": {"cartao": True, "rate": "+16%", "tipo": "seguir", "fala": "Segue o Resenha FC! Qual lance foi o mais engraçado? Comenta aí!", "g_rel": 1.1, "dur_min": 3.2,
            "l1": "Qual lance foi o mais engraçado?", "l2": "Comenta aí", "atraso_pergunta": 2.2},
    "previa": [0.8, 3.2, 6.0, 9.4, 12.4, 14.8, 17.0, 20.0],
}

CFG = {"id": "rfc067", "quando": "agora", "meme": MEME,
       "publicar": {
           "titulo": "Palmeiras 2x1 Toluca, versão resenha 😂 #palmeiras",
           "descricao": "Palmeiras 2 a 1 no Toluca (09/12/2026), em Doha, pela Copa Intercontinental: Flaco López abriu o placar, Nicolás Castro empatou para o Toluca e Ramón Sosa fez o gol da vitória no segundo tempo. Próximo jogo: Mamelodi Sundowns, sábado (12/12), às 14h de Brasília, por uma vaga na final contra o PSG.\n\nVídeo de humor: as falas são trilhas de meme, não são do jogo e não são de nenhum jogador.\n\nQual lance do Toluca foi o mais engraçado? Comenta 👇\n\nFontes: Placar, Diário do Grande ABC, Nosso Palestra, Gazeta Esportiva e Jovem Pan (09/12/2026).\nLances de transmissão e trilhas de meme usados por conta e risco do canal; voz do final e gráficos com apoio de IA; escudos para fins informativos.",
           "tags": ["palmeiras", "toluca", "copa intercontinental", "meme", "verdão", "resenha fc"],
           "comentario": "Qual lance do Toluca foi o mais engraçado? Comenta 👇"}}

if __name__ == "__main__":
    et = sys.argv[1]
    if et == "meme":
        import meme
        meme.montar(CFG["meme"], AQUI, kit.pasta(CFG))
    elif et == "pacote":
        kit.pacote(CFG)
    else:
        sys.exit("etapa: meme | pacote")
