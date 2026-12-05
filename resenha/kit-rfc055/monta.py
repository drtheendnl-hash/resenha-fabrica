#!/usr/bin/env python3
"""Short rfc055 — Prévia de véspera: o que está em jogo na final da Copa do Brasil (05/12/2026).
Fontes (conferidas em 05/12/2026):
  - Grêmio 5 títulos (1989, 1994, 1997, 2001, 2016), Palmeiras 4 (1998, 2012, 2015, 2020), Cruzeiro 6: ESPN (04/12), Portal do Palestra (30/11), brasileirao.com.br (02/12).
  - Piquerez dúvida: 365Scores, Nosso Palestra, Trivela (04/12). Nardoni dúvida: 365Scores e Trivela (04/12).
  - Domingo 06/12, 16h, Mané Garrincha, jogo único, empate direto para os pênaltis: 365Scores, Trivela, ESPN, Nosso Palestra (04/12).
  - Sem foto de jogador (regra da tarefa de produção): escudos e ícones.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc055", "linhas": ["Amanhã o Palmeiras pode alcançar o Grêmio em taças da Copa do Brasil.", "O Grêmio tem cinco títulos, mas não ganha desde dois mil e dezesseis. O Palmeiras tem quatro.", "Se o Grêmio vencer, chega a seis e iguala o Cruzeiro, o maior campeão.", "Atenção nos desfalques: Piquerez é dúvida no Palmeiras, e Nardoni no Grêmio.", "Quatro da tarde, em Brasília, jogo único. Empatou, vai direto pros pênaltis."], "escudos": ["pal", "gre"], "escudos_wiki": {"cru": "Cruzeiro Esporte Clube"}, "grade": "neutro", "corte": 2.3, "quando": "2026-12-05T20:45:00-03:00", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "seguir", "fala": "Qual o seu placar? Comenta e segue pra ver o resultado."}, "publicar": {"titulo": "Final é amanhã: Palmeiras pode alcançar o Grêmio 🏆 #copadobrasil", "descricao": "Palmeiras x Grêmio, domingo (06/12), 16h, no Mané Garrincha: o Grêmio tem 5 títulos da Copa do Brasil (o último em 2016) e o Palmeiras, 4. Se o Grêmio vencer, chega a 6 e iguala o Cruzeiro. Piquerez (Palmeiras) e Nardoni (Grêmio) eram dúvidas em 04/12. Jogo único: empate leva aos pênaltis.\n\nQual o seu placar? Comenta 👇\n\nFontes: ESPN, Portal do Palestra, brasileirao.com.br, 365Scores, Trivela e Nosso Palestra.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["copa do brasil", "final", "palmeiras", "grêmio", "cruzeiro", "resenha fc"], "comentario": "Qual o seu placar para a final? 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
