#!/usr/bin/env python3
"""Short rfc050 — Grêmio já garantido na fase de grupos da Libertadores 2027 (03/12/2026).
Fontes (conferidas em 03/12/2026):
  - Grêmio na fase de grupos via Copa do Brasil após escapar da queda: Itatiaia (02/12), Terra e ESPN (03/12).
  - Mesmo perdendo a final, a vaga de grupos passa ao vice porque o Palmeiras já está nos grupos: regulamento (art. 4º) citado
    por Zona Mista (08/11); Gazeta Esportiva (08/11); Jornal Cruzeiro (27/11).
  - Grêmio 1x0 Mirassol (02/12): Gazeta Esportiva, Itatiaia, O Tempo.
  - Divergência anotada: 365Scores diz preliminar em caso de vice; prevalecem o regulamento citado e a maioria das fontes.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc050/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc050", "linhas": ["O Grêmio brigou pra não cair e já está na fase de grupos da Libertadores.", "E isso vale até se ele perder a final de domingo pro Palmeiras.", "O Palmeiras já está nos grupos. Se for campeão, a vaga direta da Copa do Brasil passa pro vice.", "Só o rebaixamento tirava essa vaga, e o um a zero no Mirassol resolveu.", "Domingo é pela taça. A Libertadores de dois mil e vinte e sete já está garantida.", "Você achou justo? Comenta."], "escudos": ["gre", "pal"], "escudos_wiki": {"mir": "Mirassol Futebol Clube"}, "grade": "azul", "corte": 2.3, "quando": "2026-12-03T19:30:00-03:00", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "seguir", "fala": "Segue pra não perder a final de domingo."}, "publicar": {"titulo": "Grêmio já está nos GRUPOS da Libertadores 2027 🤯 #gremio", "descricao": "Depois do 1 x 0 no Mirassol, que livrou o clube do rebaixamento, o Grêmio está garantido na fase de grupos da Libertadores 2027, mesmo que perca a final da Copa do Brasil no domingo (06/12): como o Palmeiras já tem vaga nos grupos, a vaga direta da Copa do Brasil passa ao vice.\n\nVocê achou justo? Comenta 👇\n\nFontes: Itatiaia (02/12), Terra e ESPN (03/12), Gazeta Esportiva e Zona Mista (08/11), Jornal Cruzeiro (27/11/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["grêmio", "libertadores 2027", "copa do brasil", "palmeiras", "final", "brasileirão", "resenha fc"], "comentario": "O Grêmio brigou contra a queda e vai direto pros grupos. Justo? Comenta 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.5], [3, 0.06, "pop", 0.45], [3, 0.8, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.8, "ding", 0.5], [5, 0.06, "pop", 0.45], [5, 0.5, "impacto", 0.55]], "retratos": {"gremio": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/gremio/gremio-quebra-tabu-e-vence-o-mirassol-pela-primeira-vez-veja-retrospecto/"], "exigir": ["grêmio", "gremio"]}, "palmeiras": {"materia": ["https://www.flashscore.com.br/noticias/futebol-copa-libertadores-da-dor-de-lima-a-gloria-eterna-o-tetracampeonato-da-resiliencia-do-palmeiras/ri4WXsHN/"], "exigir": ["palmeiras"]}}}''')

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
