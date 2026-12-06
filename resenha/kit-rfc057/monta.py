#!/usr/bin/env python3
"""Short rfc057 — Resultado da final da Copa do Brasil: Palmeiras 2 x 1 Grêmio (06/12/2026).
Fontes (conferidas em 06/12/2026, jogo encerrado):
  - Placar 2 x 1, jogo único no Mané Garrincha, penta do Palmeiras (1998, 2012, 2015, 2020): O Liberal e Conmebol TV; também Exame, VAVEL, 365Scores, Lance.
  - Gols Flaco López (pênalti, 24' 1T) e Jhon Arias (39' 1T), Grêmio descontou aos 33' do 2T: O Liberal; Conmebol TV confirma autores e 33' do 2T.
  - Palmeiras com um a menos após expulsão de Vitor Roque: O Liberal e VAVEL. (A Conmebol TV atribui a expulsão ao Grêmio; prevalecem as duas fontes que concordam.)
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc057", "linhas": ["O Palmeiras é pentacampeão da Copa do Brasil: dois a um no Grêmio, em Brasília.", "Flaco López abriu de pênalti, aos vinte e quatro minutos, e Jhon Arias ampliou aos trinta e nove.", "O Grêmio descontou aos trinta e três do segundo tempo, mas não achou o empate.", "E o Palmeiras ainda terminou com um a menos, depois da expulsão de Vitor Roque.", "É o quinto título, depois de mil novecentos e noventa e oito, doze, quinze e vinte."], "escudos": ["pal", "gre"], "grade": "neutro", "corte": 2.3, "quando": "agora", "retratos": {"festa": {"materia": ["https://exame.com/esporte/palmeiras-vence-o-gremio-e-e-pentacampeao-da-copa-do-brasil/", "https://www.365scores.com/pt-br/news/magazine/palmeiras-vence-gremio-campeao-copa-do-brasil/", "https://tmc.com.br/esporte/palmeiras-vence-o-gremio-e-conquista-o-pentacampeonato-da-copa-do-brasil/"], "exigir": ["palmeiras", "penta", "campe"]}}, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "seguir", "fala": "Qual foi o melhor momento da final? Comenta e segue pra ver o próximo."}, "publicar": {"titulo": "Palmeiras PENTA da Copa do Brasil: 2 x 1 no Grêmio 🏆 #copadobrasil", "descricao": "Palmeiras 2 x 1 Grêmio, domingo (06/12), no Mané Garrincha, em Brasília: Flaco López (pênalti) e Jhon Arias fizeram no 1º tempo, o Grêmio descontou no 2º e o Palmeiras terminou com um a menos após a expulsão de Vitor Roque. É o 5º título do clube na Copa do Brasil (1998, 2012, 2015, 2020 e 2026).\n\nQual foi o melhor momento da final? Comenta 👇\n\nFontes: O Liberal, Conmebol TV, VAVEL, Exame e 365Scores (06/12/2026).\nFotos: Exame, 365Scores e TMC (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["copa do brasil", "final", "palmeiras", "grêmio", "penta", "resenha fc"], "comentario": "Qual foi o melhor momento da final? 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
