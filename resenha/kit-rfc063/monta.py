#!/usr/bin/env python3
"""Short rfc063 (refeito do rfc060 com imagem real) — Brasil eliminado nos pênaltis na Copa do Mundo Sub-17 (08/12/2026).
Fontes (conferidas em 08/12/2026, matérias de 07/12):
  - 0x0 e Itália 3x2 nos pênaltis, quartas, Doha: Diário do Grande ABC, Metrópoles, Olimpíada Todo Dia, Imirante.
  - 3 defesas de cada goleiro e 1 cobrança brasileira na trave: DGABC, Olimpíada Todo Dia, Imirante.
  - Pênalti para o Brasil anulado após revisão em vídeo: Olimpíada Todo Dia, Imirante.
  - Campanha 5 vitórias e 1 empate, 13 gols pró e 1 contra: Imirante, Olimpíada Todo Dia.
  - Semifinal Itália x França: DGABC, Olimpíada Todo Dia.
  - Sem nome de quem bateu (fontes divergem). Categoria de base: sem nome e sem foto de jogador (menores); imagens só de estádio, bola, rede, taça e escudos de seleção.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc063", "linhas": ["O goleiro do Brasil pegou três pênaltis. E mesmo assim, o Brasil caiu na Copa do Mundo Sub dezessete.", "Foi zero a zero com a Itália, nas quartas de final. Teve até pênalti pro Brasil, anulado depois da revisão.", "Na disputa, três a dois pra Itália. O goleiro deles também pegou três, e o Brasil ainda acertou a trave.", "E olha a campanha: cinco vitórias e um empate, treze gols marcados e só um sofrido.", "O Brasil sai sem perder nenhum jogo no tempo normal. Agora, a Itália pega a França na semifinal."], "escudos": [], "escudos_wiki": {"bra": "Brazil national football team", "ita": "Italy national football team", "fra": "France national football team"}, "fotos_banco": {"estadio": {"fonte": "commons", "q": "Khalifa International Stadium Doha"}, "rede": {"fonte": "commons", "q": "football goal net empty goal"}, "bola": {"fonte": "commons", "q": "football ball penalty spot"}, "taca": {"fonte": "commons", "q": "FIFA U-17 World Cup trophy"}}, "quando": "2026-12-08T11:30:00-03:00", "cta": {"tipo": "seguir", "fala": "Foi azar ou faltou pontaria? Comenta e segue o canal."}, "publicar": {"titulo": "Goleiro pegou 3 pênaltis e o Brasil CAIU 😳 #selecaobrasileira", "descricao": "Copa do Mundo Sub-17, quartas de final (07/12, Doha): Brasil 0 x 0 Itália, e a Itália venceu por 3 x 2 nos pênaltis. Cada goleiro defendeu três cobranças. O Brasil sai com 5 vitórias e 1 empate, 13 gols marcados e 1 sofrido.\n\nFoi azar ou faltou pontaria? Comenta 👇\n\nFontes: Diário do Grande ABC, Metrópoles, Olimpíada Todo Dia e Imirante (07/12).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["brasil sub-17", "copa do mundo sub-17", "penaltis", "resenha fc"], "comentario": "Foi azar ou faltou pontaria? 👇"}, "grade": "neutro", "corte": 2.3, "clipes": {}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
