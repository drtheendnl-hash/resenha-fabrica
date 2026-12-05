#!/usr/bin/env python3
"""Short rfc054 — Neymar chama Ganso para o Santos (05/12/2026).
Fontes (matérias de 04/12/2026, conferidas em 05/12):
  - Neymar ligou para Ganso e o convidou para o Santos em 2027: Metrópoles, O Liberal, TMC, Saudações Tricolores.
  - Fala de Neymar (falar com o CEO, assinar e "já era"): Metrópoles, TMC, Correio Braziliense, Saudações Tricolores.
  - Fala de Ganso ("estamos conversando"): Correio Braziliense, Saudações Tricolores (entrevista à ESPN).
    Divergência anotada: Terra diz que Ganso ainda não tinha recebido convite; prevaleceu a maioria e a admissão do próprio Neymar.
  - Contrato de Ganso com o Fluminense até o fim de dezembro: TMC, Terra, Saudações Tricolores, VTV News; proposta de renovação: Saudações, O Liberal.
  - Juntos no Santos: Copa do Brasil 2010 e Libertadores 2011: O Liberal, Terra, VTV News, Correio Braziliense.
  - Sem foto de jogador (regra da tarefa de produção): escudos e ícones.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc054", "linhas": ["Neymar ligou para um velho parceiro de taças: o Ganso.", "O convite é pra voltar a jogar no Santos em dois mil e vinte e sete.", "Segundo Neymar, se ele topar, é só falar com o CEO, assinar o contrato e já era.", "E o Ganso? Disse que os dois estão conversando. Mas nada foi assinado.", "O contrato dele com o Fluminense acaba no fim de dezembro, e o clube tenta renovar.", "Juntos no Santos, eles ganharam a Copa do Brasil de dois mil e dez e a Libertadores de dois mil e onze."], "escudos": ["flu"], "escudos_wiki": {"san": "Santos Futebol Clube"}, "grade": "neutro", "corte": 2.3, "quando": "2026-12-05T11:30:00-03:00", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "compartilhar", "fala": "Essa dupla ainda dá jogo? Comenta e manda pro amigo santista."}, "publicar": {"titulo": "Neymar LIGOU pro Ganso: volta ao Santos? 📞 #santos", "descricao": "Neymar contou que ligou para Ganso e o convidou para jogar no Santos em 2027. Ganso diz que os dois estão conversando; nada foi assinado. O contrato do meia com o Fluminense vai até o fim de dezembro, e o clube tenta renovar. Juntos no Santos, ganharam a Copa do Brasil de 2010 e a Libertadores de 2011.\n\nEssa dupla ainda dá jogo? Comenta 👇\n\nFontes: Metrópoles, O Liberal, TMC, Correio Braziliense, Saudações Tricolores e Terra (04/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["neymar", "ganso", "santos", "fluminense", "mercado da bola", "resenha fc"], "comentario": "Neymar e Ganso juntos de novo: ainda dá jogo? 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55], [6, 0.06, "pop", 0.45], [6, 0.7, "ding", 0.55]]}''')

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
