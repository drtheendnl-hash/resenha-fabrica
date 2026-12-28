#!/usr/bin/env python3
"""Short rfc109 — Brasileirão 2027: 1ª rodada (formato "rodada em gráfico"). Edição jornal, trilha épica.
Fontes (conferidas em 28/12/2026, madrugada; as cinco páginas dão os MESMOS dez jogos da 1ª rodada, sem divergência de confronto):
  - CBF oficial 19/12/2026 18h06, "tabela básica" (https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/cbf-divulga-tabela-do-campeonato-brasileiro-serie-a-2027)
  - Lance! 19/12/2026 (https://www.lance.com.br/futebol-nacional/cbf-divulga-tabela-do-brasileirao-2027-veja-os-jogos-da-primeira-rodada.html)
  - Gazeta Esportiva 19/12/2026 (https://www.gazetaesportiva.com/campeonatos/brasileiro-serie-a/cbf-tabela-brasileirao-2027-jogos-datas-confrontos/)
  - Terra 19/12/2026 (https://www.terra.com.br/esportes/cbf-divulga-tabela-do-brasileirao-2027,b38b713db10038ec6a995d83a9652320us5gg4fc.html)
  - SP Diário 19/12/2026 (https://spdiario.com.br/noticias/esportes/cbf-divulga-tabela-do-brasileirao-2027-veja-os-jogos-da-primeira-rodada.html), mesma lista de jogos (foto da taça usada no vídeo)
  - Exame 20/12/2026 (https://exame.com/esporte/cbf-divulga-tabela-do-brasileirao-2027-veja-todos-os-jogos-e-datas/)
  Jogos da 1ª rodada (27 e 28/01/2027): Fluminense x Mirassol; Vasco x Corinthians; Palmeiras x Fortaleza; São Paulo x Bahia; Novorizontino x Coritiba; Atlético-MG x Juventude; Grêmio x Red Bull Bragantino; Athletico-PR x Santos; Vitória x Cruzeiro; Vila Nova x Flamengo. Última rodada: 1º/12/2027 (CBF).
  Observação ao revisor: a tabela é "básica": dias e horários de cada jogo, estádios e transmissões AINDA SERÃO CONFIRMADOS pela CBF (Gazeta e Terra); a fala diz isso e não cita horário nem estádio. Lance dá só "27/01" na 1ª rodada; CBF, Gazeta, Terra e Exame dão 27 e 28/01; a fala usa "27 e 28". Assunto já tinha entrado no rfc090 (19/12) só como regras do campeonato; os confrontos da 1ª rodada são informação nova.
  Imagens: troféu/taça das próprias páginas (sem pessoas); clipes de banco em 2 cenas (sem torcida).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Contra quem o seu time estreia no Brasileirão de dois mil e vinte e sete? A CBF já divulgou a primeira rodada.",
 "A bola rola nos dias vinte e sete e vinte e oito de janeiro. Tem Fluminense e Mirassol, Vasco e Corinthians, Palmeiras e Fortaleza, São Paulo e Bahia, e Novorizontino e Coritiba.",
 "E ainda Atlético-MG e Juventude, Grêmio e Bragantino, Athletico e Santos, Vitória e Cruzeiro, e Vila Nova e Flamengo.",
 "O campeonato termina em primeiro de dezembro. Dias e horários de cada jogo a CBF ainda vai confirmar."
]
CFG = {
 "escudos": ["flu","vas","cor","pal","sao","cam","gre","rbb","vit","fla"],
 "escudos_wiki": {"bah": "Esporte Clube Bahia", "mir": "Mirassol Futebol Clube", "for": "Fortaleza Esporte Clube", "nov": "Grêmio Novorizontino", "cfc": "Coritiba Foot Ball Club", "juv": "Esporte Clube Juventude", "cap": "Club Athletico Paranaense", "san": "Santos Futebol Clube", "cru": "Cruzeiro Esporte Clube", "vnv": "Vila Nova Futebol Clube"},
 "quando": "2026-12-28T18:30:00-03:00",
 "retratos": {
  "ta1": {"materia": ["https://www.cbf.com.br/futebol-brasileiro/noticias/campeonato-brasileiro-serie-a/a/cbf-divulga-tabela-do-campeonato-brasileiro-serie-a-2027"], "exigir": ["brasileir"]},
  "ta2": {"materia": ["https://www.lance.com.br/futebol-nacional/cbf-divulga-tabela-do-brasileirao-2027-veja-os-jogos-da-primeira-rodada.html"], "exigir": ["brasileir"]},
  "ta3": {"materia": ["https://spdiario.com.br/noticias/esportes/cbf-divulga-tabela-do-brasileirao-2027-veja-os-jogos-da-primeira-rodada.html"], "exigir": ["brasileir"]},
  "ta4": {"materia": ["https://www.terra.com.br/esportes/cbf-divulga-tabela-do-brasileirao-2027,b38b713db10038ec6a995d83a9652320us5gg4fc.html"], "exigir": ["brasileir"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "compartilhar", "fala": "Qual estreia é a mais perigosa pro seu time? Responde nos comentários e manda pro amigo rival."},
 "publicar": {
  "titulo": "Brasileirão 2027: contra quem seu time estreia? 📅 #brasileirao",
  "descricao": "A CBF divulgou a tabela básica do Brasileirão 2027. A 1ª rodada, em 27 e 28 de janeiro: Fluminense x Mirassol, Vasco x Corinthians, Palmeiras x Fortaleza, São Paulo x Bahia, Novorizontino x Coritiba, Atlético-MG x Juventude, Grêmio x Red Bull Bragantino, Athletico-PR x Santos, Vitória x Cruzeiro e Vila Nova x Flamengo. A última rodada é em 1º de dezembro de 2027. Dias e horários de cada jogo, estádios e transmissões ainda serão confirmados pela CBF.\n\nQual estreia é a mais perigosa pro seu time? Comenta 👇\n\nFontes: CBF, Lance!, Gazeta Esportiva, Terra e Exame (19 e 20/12/2026).\nFotos: CBF, Lance!, SP Diário e Terra (taça do Brasileirão; créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#brasileirao #brasileirao2027 #futebol #shorts",
  "tags": ["brasileirão 2027", "primeira rodada", "tabela do brasileirão", "cbf", "resenha fc"],
  "comentario": "Qual estreia é a mais perigosa pro seu time? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc109"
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
