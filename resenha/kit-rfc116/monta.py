#!/usr/bin/env python3
"""Short rfc116 — Estaduais 2027: quando começa o seu? (Mineiro 03/01, Paulistão 09 e 10/01, Carioca 13/01). Formato gráfico (rodadaCards), edição tv, trilha épica.
Fontes (lidas em 01/01/2027, madrugada; todas 2026, datas sujeitas a alteração):
  - Paulistão 2027, 1ª rodada (tabela da FPF, horários de Brasília): Itatiaia 22/12 13h57 (https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/campeonato-paulista/campeonato-paulista-2027-veja-datas-e-horarios-dos-jogos-da-primeira-fase/); Tribuna do Sertão/Estadão Conteúdo 22/12 (https://www.tribunadosertao.com.br/esportes/2026/12/22/1051267-fpf-detalha-tabela-da-primeira-fase-do-paulistao-2027-veja-datas-e-horarios). Jogos usados: sáb 09/01 Corinthians x Novorizontino 16h e Capivariano x Palmeiras 20h30; dom 10/01 Santos x Guarani 16h e São Paulo x Mirassol 20h30 (mandante = 1º nome; Corinthians na Neo Química Arena e Santos na Vila Belmiro segundo a Tribuna). Observação ao revisor: o texto da Tribuna diz "São Paulo enfrenta o São Bernardo", mas a lista da própria matéria e a Itatiaia dizem São Paulo x Mirassol (usado); Flashscore e Revista Oeste falam em Paulistão "em 10 de janeiro / fim de semana de 10", a tabela da FPF (fonte mais oficial) tem jogos já no sábado 09/01.
  - Mineiro 2027 abre domingo 03/01: Flashscore (https://www.flashscore.com.br/noticias/quando-comecam-os-estaduais-de-2027-veja-as-datas-dos-principais-campeonatos-do-brasil/Gjy3cyNb/); Revista Oeste 22/12 10h16 (https://revistaoeste.com/esporte/quando-comeca-campeonato-mineiro-2027/).
  - Carioca 2027 começa quarta 13/01: Flashscore (mesma URL); Revista Oeste 21/12 (https://revistaoeste.com/esporte/quando-voltam-jogos-futebol-brasileiro-calendario-2027/).
  - NÃO usados: Baianão (9/01, só Bahia Notícias), Pernambucano (fontes discordam: 2 ou 3/01), Cearense e Goiano (só Flashscore), Lance "quando começa o Mineiro" (é de 2026).
  - Sem fotos de pessoas; clipes de banco + escudos.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Já sabe quando começa o estadual do seu time? O Mineiro abre neste domingo, dia três de janeiro.",
 "O Paulistão começa no sábado, dia nove: o Corinthians recebe o Novorizontino às dezesseis horas, e o Palmeiras visita o Capivariano às vinte e trinta.",
 "No domingo, o Santos recebe o Guarani às dezesseis horas, e o São Paulo enfrenta o Mirassol às vinte e trinta.",
 "E o Carioca só começa na quarta, dia treze de janeiro. As datas podem mudar."
]
def clip(q, ex, res):
    return {"buscas": [{"q": q, "exigir": ex, "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": [res]}
CFG = {
 "escudos": ["cor", "pal", "sao", "fla", "vas", "bot", "flu", "cam"],
 "escudos_wiki": {"nvz": "Grêmio Novorizontino", "cpv": "Capivariano Futebol Clube", "san": "Santos Futebol Clube", "gua": "Guarani Futebol Clube", "mir": "Mirassol Futebol Clube", "cru": "Cruzeiro Esporte Clube"},
 "quando": "2027-01-01T18:30:00-03:00",
 "retratos": {},
 "clipes": {
  "0": clip("football stadium empty seats", ["stadium", "football", "soccer"], "mixkit:estadio"),
  "1": clip("soccer ball rolling grass", ["soccer", "football", "ball"], "mixkit:bola"),
  "2": clip("football field goalpost sunset", ["football", "soccer", "goal", "field"], "mixkit:estadio"),
  "3": clip("soccer stadium lights evening", ["stadium", "football", "soccer"], "mixkit:bola"),
  "4": clip("soccer pitch aerial", ["soccer", "football", "pitch", "field"], "mixkit:bola")
 },
 "cta": {"tipo": "pergunta", "fala": "Qual estreia você não perde? Comenta o jogo aí."},
 "publicar": {
  "titulo": "Estaduais 2027: quando começa o seu? Paulistão dia 9 📅 #estaduais",
  "descricao": "Estaduais 2027 (datas sujeitas a alteração): o Mineiro abre no domingo, 03/01; o Paulistão começa no sábado, 09/01, com Corinthians x Novorizontino (16h) e Capivariano x Palmeiras (20h30), e no domingo, 10/01, com Santos x Guarani (16h) e São Paulo x Mirassol (20h30), horários de Brasília; o Carioca começa na quarta, 13/01.\n\nQual estreia você não perde? Comenta o jogo 👇\n\nFontes: Itatiaia e Tribuna do Sertão/Estadão Conteúdo (tabela da FPF, 22/12/2026), Flashscore e Revista Oeste (calendário dos estaduais, 21 e 22/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#estaduais #paulistao #futebol #shorts",
  "tags": ["estaduais 2027", "paulistão 2027", "campeonato mineiro", "campeonato carioca", "resenha fc"],
  "comentario": "Qual estreia você não perde? Comenta o jogo 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc116"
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
