#!/usr/bin/env python3
"""Short rfc059 — Prévia Barcelona x Manchester City, Champions (07/12/2026).
Fontes (conferidas em 07/12/2026):
  - Terça 08/12, 17h de Brasília, Spotify Camp Nou, 6ª rodada: Auvaro Maia e Antenados na TV (06/12); Bundesliga.com (metadado 20:00 UTC = 17h BRT).
  - Barcelona 4º com 12 pts, City 8º com 10 pts (antes da rodada): Auvaro Maia, Antenados e Bundesliga.com (tabela); Trivela confirma o City em 8º.
  - Top 8 direto às oitavas, 9º ao 24º playoff; SBT (cobertura 16h45), TNT e HBO Max: Auvaro Maia e Antenados.
  - Não entrou: desfalques (nenhuma fonte cita). Auvaro e Antenados citam a mesma origem (SBT Sports) na tabela; Bundesliga.com confirma de forma independente.
  - Sem foto de jogador (regra da tarefa de produção): escudos e ícones.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"linhas": ["Terça, às cinco da tarde em Brasília, tem Barcelona contra Manchester City, pela Champions.", "O Barça é o quarto, com doze pontos. O City é o oitavo, com dez.", "Os oito primeiros vão direto pras oitavas de final. Do nono ao vigésimo quarto, é playoff.", "Ou seja: o City está na última vaga do grupo dos oito, e joga no Camp Nou.", "A TV aberta passa, no SBT. Tem também na TNT e no HBO Max."], "escudos": ["bar"], "escudos_wiki": {"mci": "Manchester City F.C."}, "quando": "2026-12-07T20:45:00-03:00", "cta": {"tipo": "seguir", "fala": "Quem leva, Barça ou City? Comenta e segue o canal."}, "publicar": {"titulo": "Barça x City amanhã: quem fica no top 8? 🔥 #championsleague", "descricao": "Champions League, 6ª rodada da fase de liga: Barcelona x Manchester City, terça (08/12), às 17h de Brasília, no Spotify Camp Nou. O Barcelona é o 4º (12 pontos) e o City o 8º (10). Os oito primeiros vão direto às oitavas; do 9º ao 24º, playoff. Transmissão: SBT (TV aberta, cobertura a partir das 16h45), TNT e HBO Max.\n\nQuem leva, Barça ou City? Comenta 👇\n\nFontes: Auvaro Maia e Antenados na TV e Streaming (06/12), Bundesliga.com (tabela da rodada 6).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.", "tags": ["champions league", "barcelona", "manchester city", "resenha fc"], "comentario": "Quem leva, Barça ou City? 👇"}, "id": "rfc059", "grade": "neutro", "corte": 2.3, "clipes": {"0": {"buscas": [{"q": "football stadium night", "exigir": ["stadium", "football", "soccer"]}], "reserva": ["mixkit:estadio", "mixkit:torcida"]}}, "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6], [1, 0.06, "pop", 0.45], [1, 0.7, "impacto", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ding", 0.55], [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "ding", 0.55], [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]]}''')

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
