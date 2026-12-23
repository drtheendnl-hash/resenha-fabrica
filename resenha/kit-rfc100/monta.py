#!/usr/bin/env python3
"""Short rfc100 — Giro do mercado da bola 23/12/2026 (Wagner Leonardo, Claudinho, Amuzu). Edição neon, trilha épica.
Fontes (conferidas em 23/12/2026, madrugada):
  - Wagner Leonardo (Grêmio) -> Bahia, "perto", a custo zero: Flashscore 22/12 (https://www.flashscore.com.br/noticias/bahia-acerta-contratacao-de-wagner-leonardo-idolo-do-vitoria/tjpqaEdT/, diz "acerta/fechou"); A Tarde 21-22/12 (https://atarde.com.br/esportes/ecbahia/bahia-esta-proximo-de-fechar-contratacao-de-wagner-leonardo-1413430, "próximo de fechar", custo zero); Bahia Notícias 21/12 (https://www.bahianoticias.com.br/esportes/bahia/34392-bahia-avanca-por-contratacao-de-wagner-leonardo-ex-capitao-do-vitoria-e-zagueiro-do-gremio, "muito perto", custo zero). Fontes discordam do estágio (acerta x perto): usamos "perto" (mais cauteloso, sem anúncio oficial). Observação para o revisor.
  - Claudinho (Al-Sadd) -> Santos, proposta de empréstimo com opção de compra e Al-Sadd faz jogo duro: Flashscore (https://www.flashscore.pt/noticias/futebol-serie-a-santos-faz-proposta-por-claudinho-al-sadd-que-sonha-em-jogar-na-vila/WbVwxZ9s/, informação da ESPN); 365Scores 22/12 18h15 (https://www.365scores.com/pt-br/news/magazine/al-sadd-dificulta-saida-claudinho-santos/); Flashscore mercado ao vivo 22/12 15h15 (ESPN: Al-Sadd não pretende liberá-lo).
  - Amuzu (Grêmio), proposta de renovação por dois anos: ESPN 21/12 (https://www.espn.com.br/futebol/gremio/artigo/_/id/17665153/gremio-faz-oferta-renovacao-amuzu-avalia-futuro-diante-interesse-outros-clubes-brasileiros: "oficializou proposta de renovação por mais dois anos"); Portal do Gremista 22/12 (https://portaldogremista.com.br/gremio-amuzu-aproximam-renovacao-nova-proposta/, informação da GZH: Grêmio ofereceu dois anos, estafe mandou contraproposta).
  - NÃO usados (1 fonte ou divergem): duração de contrato de Wagner Leonardo (só Flashscore), valor de qualquer negócio, nacionalidade de Amuzu (fontes divergem), prazo 31/12 de Amuzu (1 fonte).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Bahia, Santos e Grêmio mexeram no mercado. Qual movimento é o mais forte?",
 "O Bahia está perto de contratar o zagueiro Wagner Leonardo, que estava no Grêmio, a custo zero.",
 "O Santos fez proposta de empréstimo por Claudinho, mas o Al-Sadd, do Catar, faz jogo duro.",
 "E o Grêmio fez proposta de renovação de dois anos ao atacante Amuzu. As conversas seguem."
]
CFG = {
 "escudos": ["gre"],
 "escudos_wiki": {"bah": "Esporte Clube Bahia", "san": "Santos Futebol Clube", "als": "Al-Sadd Sports Club"},
 "quando": "2026-12-23T10:30:00-03:00",
 "retratos": {
  "wl": {"materia": ["https://www.flashscore.com.br/noticias/bahia-acerta-contratacao-de-wagner-leonardo-idolo-do-vitoria/tjpqaEdT/"], "exigir": ["wagner leonardo"]},
  "wl2": {"materia": ["https://atarde.com.br/esportes/ecbahia/bahia-esta-proximo-de-fechar-contratacao-de-wagner-leonardo-1413430", "https://www.bahianoticias.com.br/esportes/bahia/34392-bahia-avanca-por-contratacao-de-wagner-leonardo-ex-capitao-do-vitoria-e-zagueiro-do-gremio"], "exigir": ["wagner leonardo"]},
  "cl": {"materia": ["https://www.flashscore.pt/noticias/futebol-serie-a-santos-faz-proposta-por-claudinho-al-sadd-que-sonha-em-jogar-na-vila/WbVwxZ9s/"], "exigir": ["claudinho"]},
  "cl2": {"materia": ["https://www.365scores.com/pt-br/news/magazine/al-sadd-dificulta-saida-claudinho-santos/"], "exigir": ["claudinho"]},
  "am": {"materia": ["https://www.espn.com.br/futebol/gremio/artigo/_/id/17665153/gremio-faz-oferta-renovacao-amuzu-avalia-futuro-diante-interesse-outros-clubes-brasileiros"], "exigir": ["amuzu"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball kick slow motion", "exigir": ["ball", "soccer", "football"], "excluir": ["fans", "crowd", "flag", "people", "child", "children", "kid", "kids", "boy", "girl", "young"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "seguir", "fala": "Qual desses movimentos é o mais forte? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Mercado da bola 23/12: Bahia, Santos e Grêmio mexem 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (23/12/2026): o Bahia está perto de contratar o zagueiro Wagner Leonardo, do Grêmio, a custo zero; o Santos fez proposta de empréstimo por Claudinho, do Al-Sadd, que faz jogo duro; e o Grêmio fez proposta de renovação de dois anos ao atacante Amuzu.\n\nQual movimento é o mais forte? Comenta 👇\n\nFontes: Flashscore, A Tarde, Bahia Notícias, 365Scores e Portal do Gremista (21 a 22/12/2026), que citam ESPN e GZH.\nFotos: Flashscore, A Tarde, 365Scores e Portal do Gremista (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #bahia #santos #gremio #shorts",
  "tags": ["mercado da bola", "bahia", "santos", "gremio", "resenha fc"],
  "comentario": "Qual movimento é o mais forte? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc100"
}
CFG["linhas"] = LINHAS

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
