#!/usr/bin/env python3
"""Short rfc053 — Atlético-MG campeão da Copa do Brasil Sub-20 (04/12/2026).
Fontes (conferidas em 04/12/2026, jogo encerrado):
  - Atlético-MG 2x2 Palmeiras, 5x3 nos pênaltis, empate aos 48 do 2º tempo, Arena Barueri: CBF, Itatiaia, Olimpíada Todo Dia.
  - Títulos: Atlético 2017 e 2026; Palmeiras 2019 e 2022: CBF.
  - Categoria de base: sem foto e sem nome de jogador.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc053/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc053", "linhas": ["Essa final parecia decidida. Até os quarenta e oito do segundo tempo.", "Na Copa do Brasil sub vinte, o Palmeiras vencia o Atlético Mineiro por dois a um.", "Aí veio um chute de fora da área, nos acréscimos, e o Galo empatou: dois a dois.", "Nos pênaltis, o Galo defendeu uma cobrança, fez cinco a três e é campeão.", "É o segundo título do Atlético nessa copa. Agora ele iguala o próprio Palmeiras.", "Essa base do Galo merece chance no profissional? Comenta."], "escudos": ["cam", "pal"], "escudos_wiki": {}, "grade": "azul", "corte": 2.3, "quando": "agora", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "seguir", "fala": "Segue pra não perder a final de domingo."}, "publicar": {"titulo": "Galo empata aos 48 e leva o título nos pênaltis 😱 #sub20", "descricao": "Final da Copa do Brasil Sub-20 2026 (04/12, Arena Barueri): Atlético-MG 2 x 2 Palmeiras, com empate do Galo aos 48 do 2º tempo, e 5 x 3 nos pênaltis. É o segundo título do Atlético na competição (o primeiro foi em 2017), mesmo número do Palmeiras (2019 e 2022).\n\nEssa base do Galo merece chance no profissional? Comenta 👇\n\nFontes: CBF, Itatiaia e Olimpíada Todo Dia (04/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["copa do brasil sub-20", "atlético-mg", "galo", "palmeiras", "base", "pênaltis", "resenha fc"], "comentario": "Essa base do Galo merece chance no profissional? Comenta 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.6], [2, 0.06, "pop", 0.45], [2, 0.7, "impacto", 0.6], [3, 0.06, "pop", 0.45], [3, 0.8, "ding", 0.5], [4, 0.06, "pop", 0.45], [4, 0.8, "ding", 0.5], [5, 0.06, "pop", 0.45], [5, 0.5, "impacto", 0.55]]}''')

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
