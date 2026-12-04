#!/usr/bin/env python3
"""Short rfc051 — Samuel Lino leva a Bola de Ouro do Bola de Prata 2026 (04/12/2026).
Fontes (conferidas em 04/12/2026; matérias de 03/12):
  - Lino é o Bola de Ouro: Lance!, Tribuna do Sertão, Rede 98, A Crítica, Alô Alô Bahia, NC News, Mix Vale.
  - 14 gols e 9 assistências no Brasileirão: Tribuna do Sertão, Rede 98, Alô Alô Bahia.
  - Troféu entregue por Zico: Rede 98, Alô Alô Bahia, Mix Vale.
  - Gol do empate (1x1) com o Palmeiras que garantiu o título, 36ª rodada: Lance!, Mix Vale, Alô Alô Bahia.
  - Superou Matheus Pereira e Luciano Juba (finalistas; sem ordem de 2º/3º): Rede 98 e Alô Alô Bahia.
  - Flamengo e Palmeiras com três cada na seleção: NC News e A Crítica (lista completa), Tribuna do Sertão.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc051", "linhas": ["Quatorze gols, nove assistências e a Bola de Ouro: Samuel Lino é o craque do Brasileirão.", "O atacante do Flamengo recebeu o troféu das mãos do Zico.", "Foi dele o gol do empate com o Palmeiras que garantiu o título.", "Ele superou os outros dois finalistas: Matheus Pereira, do Cruzeiro, e Luciano Juba, do Bahia.", "Na seleção da Bola de Prata, Flamengo e Palmeiras colocaram três jogadores cada.", "Foi justo, ou o craque era outro? Comenta."], "escudos": ["fla", "pal"], "escudos_wiki": {"cru": "Cruzeiro Esporte Clube", "bah": "Esporte Clube Bahia"}, "grade": "vermelho", "quando": "2026-12-04T11:30:00-03:00", "cta": {"tipo": "curtir", "fala": "Concorda com a escolha? Deixa o like. É de graça e ajuda o canal."}, "retratos": {"lino": {"materia": ["https://www.lance.com.br/flamengo/samuel-lino-e-eleito-melhor-jogador-do-brasileirao-de-2026-e-vence-bola-de-ouro.html"], "exigir": ["samuel lino"]}}, "publicar": {"titulo": "Samuel Lino é o craque do Brasileirão 2026 🏆 #flamengo", "descricao": "Samuel Lino, do Flamengo, levou a Bola de Ouro do Bola de Prata 2026: 14 gols e 9 assistências no Brasileirão, troféu entregue por Zico. Os outros finalistas foram Matheus Pereira (Cruzeiro) e Luciano Juba (Bahia).\n\nFoi justo? Comenta 👇\n\nFontes: Lance!, Rede 98, Alô Alô Bahia, A Crítica, NC News e Mix Vale (03/12/2026).\nFoto: Lance! https://www.lance.com.br/flamengo/samuel-lino-e-eleito-melhor-jogador-do-brasileirao-de-2026-e-vence-bola-de-ouro.html\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["samuel lino", "bola de ouro", "bola de prata", "flamengo", "brasileirão", "zico", "resenha fc"], "comentario": "Samuel Lino foi mesmo o craque do Brasileirão? Se não, quem era? Comenta 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]], "corte": 2.3, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}}''')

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
