#!/usr/bin/env python3
"""Short rfc049 — Pedro e Viveros dividem a artilharia do Brasileirão 2026 (03/12/2026).
Fontes (conferidas em 03/12/2026):
  - Pedro e Viveros, 21 gols cada, primeira artilharia dos dois: CBF, Gazeta Esportiva, CNN Brasil e A Tarde.
  - Nenhum marcou na última rodada: Gazeta Esportiva; Flamengo 0x0 Chapecoense: O Tempo, 365Scores e CNN Brasil.
  - Gabigol (Santos) em 3º com 16 gols: CNN Brasil, A Tarde e Gazeta Esportiva.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc049/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id": "rfc049", "linhas": ["O Brasileirão acabou com dois artilheiros empatados.", "Pedro, do Flamengo, e Viveros, do Athletico Paranaense, fizeram vinte e um gols cada.", "Pedro tinha a última rodada pra passar na frente, mas o Flamengo ficou no zero a zero com a Chapecoense.", "É a primeira vez que cada um deles termina como artilheiro do campeonato.", "Quem chegou mais perto foi o Gabigol, do Santos, com dezesseis.", "Quem foi o melhor atacante: Pedro ou Viveros? Comenta."], "escudos": ["fla"], "escudos_wiki": {"cap": "Club Athletico Paranaense", "cha": "Associação Chapecoense de Futebol", "san": "Santos Futebol Clube"}, "grade": "neutro", "corte": 2.3, "quando": "2026-12-03T11:30:00-03:00", "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "cta": {"tipo": "compartilhar", "fala": "Manda pro amigo que vai defender o Pedro. É de graça."}, "publicar": {"titulo": "Brasileirão terminou com DOIS artilheiros 😳 #brasileirao", "descricao": "Pedro (Flamengo) e Kevin Viveros (Athletico-PR) dividem a artilharia do Brasileirão 2026, com 21 gols cada. É a primeira vez que cada um termina como artilheiro do campeonato. Gabigol (Santos) vem em terceiro, com 16.\n\nPedro ou Viveros? Comenta 👇\n\nFontes: CBF, Gazeta Esportiva, CNN Brasil, A Tarde e O Tempo (02 e 03/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["brasileirão", "artilharia", "pedro", "viveros", "flamengo", "athletico-pr", "gabigol", "resenha fc"], "comentario": "Quem foi o melhor atacante do Brasileirão: Pedro ou Viveros? Comenta 👇"}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.5], [3, 0.06, "pop", 0.45], [3, 0.8, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.8, "ding", 0.5], [5, 0.06, "pop", 0.45], [5, 0.5, "impacto", 0.55]], "retratos": {"pedro": {"materia": ["https://www.flashscore.com.br/noticias/pedro-redescobre-versao-mais-letal-e-assume-artilharia-do-brasileirao/tbAIoXPp/", "https://acritica.net/esportes/futebol/pedro-artilharia-brasileirao-neymar-501-gols/"], "exigir": ["pedro"], "q": "Pedro Guilherme Flamengo 2023"}, "viveros": {"materia": ["https://www.flashscore.com.br/noticias/futebol-brasileirao-betano-viveros-brilha-como-artilheiro-do-brasileirao-mas-fica-fora-da-copa-do-mundo/A16xdLVa/", "https://www.bandab.com.br/esporte/times/athletico/gols-caracteristicas-viveros-artilheiro-athletico/"], "exigir": ["viveros"]}}}''')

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
