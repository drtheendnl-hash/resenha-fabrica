#!/usr/bin/env python3
"""Short rfc058 — Libertadores 2027: 8 brasileiros, Santos e Athletico na Pré (07/12/2026).
Fontes (conferidas em 07/12/2026):
  - 6 clubes direto nos grupos (Flamengo, Palmeiras, Cruzeiro, Fluminense, Bahia, Grêmio) e Athletico-PR e Santos na Pré: Bolavip Brasil (03/12), Revista Oeste (03/12), O Tempo (04/12).
  - Brasileiros entram na 2ª fase da Pré, 17 e 24/02/2027: Bolavip, Revista Oeste, Trivela (27/11).
  - Sorteio da fase de grupos em 17/03/2027: Bolavip, Oeste, O Tempo, Trivela, Gazeta Esportiva.
  - Divergências anotadas: Trivela (27/11, antes do fim do Brasileirão) fala em 7 vagas; Gazeta (25/08) traz outras datas das fases preliminares. Valeram as fontes de 03-04/12, que concordam.
  - Não entrou: local do sorteio e início da fase de grupos (fontes divergem).
  - Sem foto de jogador (regra da tarefa de produção): escudos e ícones.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"linhas": ["Oito brasileiros na Libertadores de dois mil e vinte e sete. Mas dois ainda precisam jogar a Pré.", "Seis já estão na fase de grupos: Flamengo, Palmeiras, Cruzeiro, Fluminense, Bahia e Grêmio.", "Santos e Athletico-PR ficaram com a Pré-Libertadores.", "Eles entram na segunda fase, nos dias dezessete e vinte e quatro de fevereiro.", "E o sorteio dos grupos só acontece em dezessete de março."], "escudos": ["fla", "pal", "flu", "gre"], "escudos_wiki": {"cru": "Cruzeiro Esporte Clube", "bah": "Esporte Clube Bahia", "san": "Santos Futebol Clube", "cap": "Club Athletico Paranaense"}, "quando": "2026-12-07T11:30:00-03:00", "cta": {"tipo": "seguir", "fala": "Santos ou Athletico: quem passa a Pré? Comenta e segue o canal."}, "publicar": {"titulo": "Santos e Athletico vão jogar a Pré-Libertadores 😬 #libertadores", "descricao": "Libertadores 2027: o Brasil tem oito representantes. Seis entram direto na fase de grupos (Flamengo, Palmeiras, Cruzeiro, Fluminense, Bahia e Grêmio) e dois disputam a Pré-Libertadores (Santos e Athletico-PR), que começa na segunda fase, em 17 e 24 de fevereiro. O sorteio da fase de grupos é em 17 de março de 2027. Datas podem mudar.\n\nSantos ou Athletico: quem passa a Pré? Comenta 👇\n\nFontes: Bolavip Brasil (03/12), Revista Oeste (03/12), O Tempo (04/12) e Trivela (27/11).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["libertadores", "libertadores 2027", "pré-libertadores", "santos", "athletico-pr", "resenha fc"], "comentario": "Santos ou Athletico: quem passa a Pré? 👇"}, "id": "rfc058", "grade": "neutro", "corte": 2.3, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
