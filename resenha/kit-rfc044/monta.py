#!/usr/bin/env python3
"""Short rfc044 — meme do gol do tetra: Ramón Sosa, Palmeiras 1 x 0 Estudiantes (rascunho de 30/11/2026).
Fontes (conferidas em 30/11/2026):
  - CONMEBOL (gol.conmebol.com): Palmeiras 1 x 0 Estudiantes, gol de Ramón Sosa no 2º tempo, Estádio Centenário (Montevidéu), 28/11/2026.
  - Gazeta Esportiva: mesmo placar, gol de Sosa, quarto título da Libertadores (1999, 2020, 2021 e 2026).
  Observação do revisor: as fontes divergem no minuto do gol (7' e 6' do 2º tempo); o vídeo e a descrição não citam minuto.
Material do Jonatan (Drive): lance (35 MB, 60 s) e trilha de meme "Esse dia foi LOUCO! pt18" (mp3). Risco aceito por ele em 30/11/2026.
Estilo: resenha/estilo-meme.md. Motor: resenha/motor3/meme.py. Uso (workflow resenha-meme.yml): python main/resenha/kit-rfc044/monta.py <meme|pacote>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit  # noqa: E402

CFG = json.loads(r'''{"id": "rfc044", "quando": "agora", "meme": {"id": "rfc044", "video": "GOL | PALMEIRAS X ESTUDIANTES", "audio": {"arq": "Esse dia foi LOUCO! 😳 pt18 #palmeiras #flamengo #engraçado #futebol (1).mp3", "ate": 15.4, "fade": 0.3, "ganho": 1.0}, "marca": "@resenhafc", "placar": {"esq": "pal", "dir": "est", "wiki": {"est": "Estudiantes de La Plata"}, "estados": [[0, "0 x 0"], [12.0, "1 x 0"]]}, "segmentos": [{"ini": 34.2, "dur": 1.25, "saida": 1.55, "pan": [[0, 0.62], [1.55, 0.69]], "tilt": [[0, 0.72], [1.55, 0.78]], "zoom": [[0, 1.5], [1.55, 1.8]]}, {"ini": 35.45, "dur": 1.05, "saida": 1.35, "pan": [[0, 0.69], [0.45, 0.66], [1.35, 0.37]], "tilt": [[0, 0.78], [0.45, 0.75], [1.35, 0.45]], "zoom": [[0, 1.7], [1.35, 1.4]]}, {"ini": 36.8, "dur": 1.0, "saida": 1.5, "pan": [[0, 0.3], [1.5, 0.3]], "tilt": [[0, 0.4], [1.5, 0.4]], "zoom": [[0, 1.6], [1.5, 1.9]]}, {"ini": 37.7, "dur": 0.9, "saida": 1.34, "pan": [[0, 0.3], [1.34, 0.16]], "tilt": [[0, 0.55], [1.34, 0.55]], "zoom": [[0, 1.5], [1.34, 1.5]]}, {"ini": 47.2, "dur": 0.6, "saida": 0.66, "pan": [[0, 0.41], [0.66, 0.38]], "tilt": [[0, 0.55], [0.66, 0.6]], "zoom": [[0, 1.2], [0.66, 2.2]]}, {"ini": 6.0, "dur": 1.1, "saida": 1.28, "pan": [[0, 0.42], [1.28, 0.36]], "tilt": [[0, 0.58], [1.28, 0.6]], "zoom": [[0, 2.0], [1.28, 2.2]]}, {"ini": 46.0, "dur": 0.7, "saida": 0.56, "pan": [[0, 0.5], [0.56, 0.5]], "tilt": [[0, 0.5], [0.56, 0.48]], "zoom": [[0, 1.0], [0.56, 1.9]]}, {"ini": 46.1, "dur": 0.9, "saida": 1.16, "pan": [[0, 0.76], [1.16, 0.72]], "tilt": [[0, 0.58], [1.16, 0.6]], "zoom": [[0, 2.5], [1.16, 2.7]]}, {"ini": 47.0, "dur": 2.2, "saida": 2.6, "pan": [[0, 0.45], [2.6, 0.5]], "tilt": [[0, 0.58], [2.6, 0.62]], "zoom": [[0, 1.0], [2.6, 1.3]]}, {"ini": 42.85, "dur": 0.8, "saida": 0.8, "pan": [[0, 0.5], [0.8, 0.5]], "zoom": [[0, 1.0], [0.8, 1.0]]}, {"congela": 42.1, "saida": 1.3, "pan": [[0, 0.3], [1.3, 0.3]], "tilt": [[0, 0.62], [1.3, 0.62]], "zoom": [[0, 1.0], [1.3, 1.3]]}, {"ini": 16.0, "dur": 2.1, "saida": 2.4, "pan": [[0, 0.55], [2.4, 0.52]], "zoom": [[0, 1.0], [2.4, 1.0]]}], "legendas": [[1.55, 2.35, "PEGA AÍ!", 110, 1180], [3.5, 4.0, "mim", 96, 1180], [4.0, 4.5, "DÊ!", 128, 1180], [4.5, 5.2, "QUERO NÃO!", 120, 1180], [5.74, 6.4, "fica aí", 100, 1180], [6.4, 7.2, "na minha costa", 100, 1180], [7.2, 7.72, "DIRETO!", 128, 1180], [7.72, 8.22, "como é, amigo?", 96, 1180], [8.24, 8.64, "você é um", 100, 1180], [8.64, 9.4, "ROBÃO!", 140, 1180], [12.0, 12.8, "GOOOL!", 190, 1230], [13.0, 14.1, "EU TENTEI!", 140, 1180]], "sfx": [{"tipo": "pancada", "t": 12.0, "g": 0.9}, {"tipo": "torcida", "t": 12.1, "g": 1.0}], "cta": {"t": 16.5, "cartao": true, "tipo": "seguir", "fala": "Curtiu? Segue o Resenha FC. É de graça e ajuda o canal. E comenta: que nota você dá pro gol do Sosa?", "l1": "Que nota pro gol do Sosa?", "l2": "Comenta de 0 a 10", "atraso_pergunta": 2.2}, "previa": [1.0, 6.0, 11.0, 12.1, 13.5, 15.5, 17.0, 18.5]}, "publicar": {"titulo": "O gol do tetra, versão resenha 😂 Palmeiras 1x0 Estudiantes #palmeiras", "descricao": "Palmeiras 1 a 0 no Estudiantes, gol de Ramón Sosa no segundo tempo da final da Libertadores, em Montevidéu (28/11/2026): o quarto título do Verdão (1999, 2020, 2021 e 2026).\n\nVídeo de humor: a fala é uma trilha de meme, não é do jogo e não é de nenhum jogador.\n\nQue nota você dá pro gol do Sosa? Comenta de 0 a 10 👇\n\nFontes: CONMEBOL e Gazeta Esportiva (28/11/2026).\nLance de transmissão e trilha de meme usados por conta e risco do canal; voz do final e gráficos com apoio de IA; escudos para fins informativos.", "tags": ["palmeiras", "libertadores", "estudiantes", "sosa", "tetra", "meme", "verdão", "resenha fc"], "comentario": "Que nota você dá pro gol do Sosa, de 0 a 10? Comenta 👇"}}''')

if __name__ == "__main__":
    et = sys.argv[1]
    if et == "meme":
        import meme
        meme.montar(CFG["meme"], AQUI, kit.pasta(CFG))
    elif et == "pacote":
        kit.pacote(CFG)
    else:
        sys.exit("etapa: meme | pacote")
