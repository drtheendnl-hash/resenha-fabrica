#!/usr/bin/env python3
"""Short rfc056 — Palmeiras x Toluca, Copa Intercontinental (prévia, 06/12/2026).
Fontes (conferidas em 06/12/2026):
  - Quarta 09/12, Estádio Jassim Bin Hamad, Doha, Palmeiras x Toluca (Derby das Américas): Tribuna de Jundiaí (28/11), Gazeta Esportiva (29/11), ClaroSports (01/12).
  - 14h de Brasília: Tribuna de Jundiaí (03/12); ClaroSports 11h (centro do México) = 14h de Brasília.
  - Vencedor pega o Mamelodi Sundowns em 12/12 (Copa Challenger): Tribuna e Gazeta. Final com o PSG em 16/12: Tribuna e Gazeta.
  - Não entrou: formato (prorrogação/pênaltis), horário do PSG e logística (fonte única).
  - Sem foto de jogador (regra da tarefa de produção): escudos e ícones.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc056", "linhas": ["Pra pegar o PSG, o Palmeiras precisa ganhar dois jogos. O primeiro é quarta, no Catar.", "Quarta, às duas da tarde em Brasília: Palmeiras contra o Toluca, do México, o Derby das Américas.", "Se vencer, enfrenta o Mamelodi Sundowns, da África do Sul, no sábado, dia doze.", "Passou? Aí vem o PSG, na final, dia dezesseis.", "Três jogos em oito dias, no Catar."], "escudos": ["pal", "tol", "sun", "psg"], "escudos_wiki": {"tol": "Deportivo Toluca F.C.", "sun": "Mamelodi Sundowns F.C.", "psg": "Paris Saint-Germain F.C."}, "grade": "neutro", "corte": 2.3, "quando": "2026-12-06T11:30:00-03:00", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "seguir", "fala": "O Palmeiras chega na final contra o PSG? Comenta e segue o canal."}, "publicar": {"titulo": "Pra pegar o PSG, o Palmeiras precisa ganhar 2 jogos 🌍 #palmeiras", "descricao": "Copa Intercontinental: quarta (09/12), 14h de Brasília, Palmeiras x Toluca (Derby das Américas), no Estádio Jassim Bin Hamad, em Doha. Quem vencer pega o Mamelodi Sundowns no sábado (12/12) pela Copa Challenger; o vencedor decide com o PSG em 16/12.\n\nO Palmeiras chega na final contra o PSG? Comenta 👇\n\nFontes: Tribuna de Jundiaí (28/11 e 03/12), Gazeta Esportiva (29/11) e ClaroSports (01/12).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["palmeiras", "copa intercontinental", "psg", "toluca", "resenha fc"], "comentario": "O Palmeiras chega na final contra o PSG? 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
