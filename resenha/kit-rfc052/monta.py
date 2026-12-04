#!/usr/bin/env python3
"""Short rfc052 — Quanto vale a final da Copa do Brasil 2026 (04/12/2026).
Fontes (conferidas em 04/12/2026):
  - Campeão R$ 78 mi, vice R$ 34 mi na final: Agora RN e Futebol News (09/11), Portal do Palestra (30/11), TMC (03/12).
  - Acumulado desde a 5ª fase: campeão até R$ 96 mi, vice até R$ 52 mi: Agora RN, Futebol News, Portal do Palestra.
  - Domingo 06/12, 16h, Mané Garrincha, Brasília: GCMais, TMC, Nosso Palestra, Tribuna de Jundiaí (03/12).
  - Empate vai para os pênaltis: TMC (diz que não há prorrogação) e Nosso Palestra (03/12).
    Divergência anotada: GCMais é ambíguo e cita prorrogação como possibilidade.
  - Imagens ilustrativas: Itatiaia (Grêmio) e Flashscore (Palmeiras campeão da Libertadores).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc052", "linhas": ["Setenta e oito milhões de reais: é o prêmio do campeão na final de domingo.", "E quem perder não sai de mãos vazias: o vice leva trinta e quatro milhões.", "São quarenta e quatro milhões de diferença em um jogo só.", "Somando as fases anteriores, o campeão da Copa do Brasil chega a noventa e seis milhões.", "Palmeiras e Grêmio jogam às quatro da tarde, em Brasília. Empatou, vai pros pênaltis.", "Quem leva essa bolada? Comenta."], "escudos": ["pal", "gre"], "grade": "neutro", "quando": "2026-12-04T19:30:00-03:00", "cta": {"tipo": "seguir", "fala": "Segue pra não perder o resultado de domingo."}, "retratos": {"taca": {"materia": ["https://tmc.com.br/esporte/gremio-x-palmeiras-guia-completo-final-copa-do-brasil-2026/"], "exigir": ["copa do brasil"]}, "palmeiras": {"materia": ["https://www.flashscore.com.br/noticias/futebol-copa-libertadores-da-dor-de-lima-a-gloria-eterna-o-tetracampeonato-da-resiliencia-do-palmeiras/ri4WXsHN/", "https://agorarn.com.br/esporte/final-copa-brasil-premiacao-palmeiras-gremio/"], "exigir": ["palmeiras"]}, "gremio": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/gremio/gremio-quebra-tabu-e-vence-o-mirassol-pela-primeira-vez-veja-retrospecto/"], "exigir": ["grêmio", "gremio"]}}, "publicar": {"titulo": "Final da Copa do Brasil vale R$ 78 MILHÕES 💰 #copadobrasil", "descricao": "Palmeiras x Grêmio, domingo (06/12), 16h, no Mané Garrincha: o campeão leva R$ 78 milhões pela final e o vice, R$ 34 milhões. Somando as fases desde a 5ª, o campeão chega a R$ 96 milhões. Empate leva aos pênaltis.\n\nQuem leva? Comenta 👇\n\nFontes: Agora RN, Futebol News, Portal do Palestra, TMC, Nosso Palestra e GCMais.\nFotos: TMC, Flashscore e Itatiaia (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["copa do brasil", "final", "palmeiras", "grêmio", "premiação", "mané garrincha", "resenha fc"], "comentario": "Quem leva os R$ 78 milhões: Palmeiras ou Grêmio? Deixa seu palpite 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]], "corte": 2.3, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}}''')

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
