#!/usr/bin/env python3
"""Short rfc065 — Tite deixa o Botafogo (09/12/2026).
Fontes (conferidas em 09/12/2026):
  - Decisão na sexta 04/12, oficializada na segunda 07/12; contrato até o fim de 2028: Tribuna de Jundiaí (04/12), Flashscore, Diário de Pernambuco e O Liberal (Estadão, 07/12), A Bola (07/12), Lance (07/12).
  - 11 jogos, 2V 2E 7D, 8 pontos de 33: Diário de Pernambuco, O Liberal, A Bola, Tribuna de Jundiaí, Flashscore.
  - Botafogo 11º (35 pts) quando Tite chegou e 17º (43 pts) no fim, rebaixado após 0 x 4 para o Santos: Flashscore, Diário de Pernambuco, A Bola.
  - Novo técnico ainda sem nome ("terá um novo comandante"): Tribuna de Jundiaí (04/12) e Lance (08/12).
  - Fotos (legenda cita Tite; elenco com legenda genérica): Lance, Diário de Pernambuco, A Bola, Flashscore.
  - Não entrou: queda da cota de TV, reapresentação em 13/01 (só Lance).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc065", "linhas": ["Contratado em setembro, Tite já saiu do Botafogo.", "A saída foi decidida na sexta e oficializada na segunda, com contrato que ia até o fim de 2028.", "Foram onze jogos: duas vitórias, dois empates e sete derrotas. Oito pontos de trinta e três.", "O Botafogo era o décimo primeiro quando ele chegou e terminou em décimo sétimo, rebaixado pra Série B.", "O novo técnico ainda não foi anunciado. Quem você quer no comando do Botafogo?"], "escudos": ["bot"], "clipes": {}, "quando": "2026-12-09T11:30:00-03:00", "retratos": {"tite1": {"materia": ["https://www.lance.com.br/botafogo/presidente-o-botafogo-explica-escolha-por-tite-e-manda-recado-a-torcida.html"], "exigir": ["tite"]}, "tite2": {"materia": ["https://www.oliberal.com/esportes/botafogo-oficializa-a-saida-do-tecnico-tite-apos-rebaixamento-para-a-serie-b-1.1202131", "https://www.lance.com.br/botafogo/botafogo-e-tite-encerram-casamento-com-marcas-irreparaveis-nos-dois-lados.html", "https://www.lance.com.br/botafogo/botafogo-oficializa-demissao-do-tecnico-tite.html", "https://www.diariodepernambuco.com.br/esportes-dp/nacional/2026/12/11730963-botafogo-oficializa-a-saida-do-tecnico-tite-apos-rebaixamento-para-a-serie-b.html"], "exigir": ["tite"]}, "tite3": {"materia": ["https://www.abola.pt/noticias/botafogo-oficializa-saida-de-tite-apos-despromocao-do-brasileirao-2026120720001168684"], "exigir": ["tite"]}, "tite4": {"materia": ["https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-botafogo-anuncia-saida-de-tite-apos-rebaixamento-a-serie-b-do-brasileirao/hAJ4DtgB/"], "exigir": ["tite"]}, "elenco": {"materia": ["https://www.lance.com.br/botafogo/olho-nos-cofres-e-no-calendario-botafogo-ve-2027-com-planejamento-delicado-na-serie-b.html"], "exigir": ["botafogo"]}}, "cta": {"tipo": "compartilhar", "fala": "Manda pro botafoguense que ainda não acreditou. É de graça e ajuda o canal."}, "publicar": {"titulo": "Tite deixa o Botafogo após 11 jogos e 8 pontos 😳 #botafogo", "descricao": "Tite deixou o Botafogo: decisão na sexta (04/12), oficializada na segunda (07/12). Contrato ia até o fim de 2028. Em 11 jogos: 2 vitórias, 2 empates e 7 derrotas (8 de 33 pontos). O time foi do 11º ao 17º lugar e caiu para a Série B. Novo técnico ainda não anunciado.\n\nQuem você quer no comando do Botafogo? Comenta 👇\n\nFontes: Flashscore, Diário de Pernambuco e O Liberal (Estadão Conteúdo), A Bola, Tribuna de Jundiaí e Lance! (04 a 08/12/2026).\nFotos das matérias citadas: Lance!, O Liberal, A Bola (IMAGO) e Flashscore (AGIF/AFP); créditos conforme as fontes (Vítor Silva/Botafogo, entre outros).\nRoteiro e narração com apoio de IA; gráficos gerados por código.", "tags": ["botafogo", "tite", "série b", "brasileirão", "resenha fc"], "comentario": "Quem você quer no comando do Botafogo? 👇"}, "grade": "neutro", "corte": 2.3, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.06, "pop", 0.45], [0, 0.7, "impacto", 0.55], [1, 0.06, "pop", 0.45], [1, 0.7, "ding", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "impacto", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "ding", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "impacto", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "ding", 0.55]]}''')

# a descrição do CFG fica como está (créditos curtos)
_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
