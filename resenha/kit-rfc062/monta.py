#!/usr/bin/env python3
"""Short rfc062 (PILOTO foto+vídeo, rascunho; refaz o rfc061 com imagem real em todas as cenas) — Prévia Palmeiras x Toluca, Copa Intercontinental (08/12/2026, véspera).
Fontes (conferidas em 08/12/2026):
  - Quarta 09/12, 14h de Brasília, Doha (Jassim Bin Hamad): Gazeta Esportiva (06/12), DGABC e Hora Brasil (07/12), Trivela (07/12).
  - Prorrogação e pênaltis se empatar: BLUP Lineup e Hora Brasil (07/12), Portal do Palestra (07/12).
  - Toluca campeão da Concachampions 2026: Wikipedia (Copa Intercontinental 2026) e TV Sim Brasil (08/12).
  - Luan no Palmeiras de 2017 a 2024: Portal do Palestra (29/11) e Nosso Palestra (01/12).
  - Paulinho (do Palmeiras) fora da lista: Gazeta Esportiva (06/12) e DGABC (07/12). (O Paulinho do Toluca é outro jogador.)
  - Vencedor pega o Mamelodi Sundowns em 12/12 e depois o PSG: Hora Brasil, DGABC, TV Sim, Portal do Palestra.
  - TV: Globo, sportv, ge TV (BLUP, Hora Brasil); CazéTV (Hora Brasil, Trivela).
  - Não entrou: Jefté, escalação provável, nome número 26 da lista (Gazeta e DGABC divergem).
  - Fotos (ilustrativas, sem nomear pessoa pela foto): Gazeta Esportiva (Palmeiras), Tribuna de Jundiaí (Palmeiras), Flashscore (Toluca, legenda 'Toluca acabou derrotado pelo Cruz Azul').
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc062", "linhas": ["Amanhã é tudo ou nada: se o Palmeiras perder pro Toluca, acabou o sonho do título mundial.", "O jogo é nesta quarta, às duas da tarde de Brasília, em Doha. O Toluca é o atual campeão da Concacaf.", "Do outro lado tem um velho conhecido: o zagueiro Luan, que jogou no Palmeiras por sete temporadas.", "O Verdão viajou sem o Paulinho. E, se empatar, tem prorrogação e depois pênaltis.", "Quem vencer pega o Mamelodi Sundowns no sábado, por uma vaga na final contra o PSG."], "escudos": ["pal"], "escudos_wiki": {"tol": "Deportivo Toluca F.C."}, "quando": "2026-12-08T20:45:00-03:00", "retratos": {"time": {"materia": ["https://www.gazetaesportiva.com/?p=3896795"], "exigir": ["palmeiras"]}, "gol1": {"materia": ["https://tribunadejundiai.com.br/mais/esportes/veja-os-detalhes-da-logistica-do-palmeiras-para-o-intercontinental-apos-a-copa-do-brasil/"], "exigir": ["palmeiras"]}, "gol2": {"materia": ["https://tribunadejundiai.com.br/mais/esportes/palmeiras-no-intercontinental-2026-veja-as-datas-e-adversarios/"], "exigir": ["palmeiras"]}, "toluca": {"materia": ["https://www.flashscore.com.br/noticias/adversario-do-palmeiras-no-intercontinental-toluca-e-eliminado-do-campeonato-mexicano/pOM30jwR/"], "exigir": ["toluca"]}}, "clipes": {"1": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}, "3": {"buscas": [{"q": "soccer fans crowd", "exigir": ["soccer", "football", "fans", "crowd", "stadium"]}], "reserva": ["mixkit:torcida", "mixkit:estadio"]}}, "cta": {"tipo": "seguir", "fala": "O Verdão passa? Deixa seu placar nos comentários e segue o canal."}, "publicar": {"titulo": "PILOTO rfc062: Palmeiras x Toluca amanhã 😬 #palmeiras", "descricao": "Copa Intercontinental: Palmeiras x Toluca, quarta (09/12), às 14h de Brasília, em Doha. Empate leva à prorrogação e aos pênaltis. Quem vencer pega o Mamelodi Sundowns no sábado (12/12), por uma vaga na final contra o PSG. TV: Globo, sportv, ge TV e CazéTV.\n\nO Verdão passa? Deixa seu placar 👇\n\nFontes: Gazeta Esportiva, Diário do Grande ABC, Hora Brasil, BLUP Lineup, TV Sim Brasil, Portal do Palestra, Nosso Palestra e Trivela (29/11 a 08/12).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["palmeiras", "toluca", "copa intercontinental", "resenha fc"], "comentario": "O Verdão passa? Deixa seu placar 👇"}, "id": "rfc061", "grade": "neutro", "corte": 2.3, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
