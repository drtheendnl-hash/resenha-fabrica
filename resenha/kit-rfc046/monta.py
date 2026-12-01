#!/usr/bin/env python3
"""Short rfc046 — Prévia: 4 times, 1 vaga na Libertadores na última rodada (01/12/2026).
Fontes (conferidas em 01/12/2026):
  - Itatiaia (29/11, 21h31): cenários da vaga do 7º, 14 vitórias para os quatro, jogos de quarta 02/12 às 21h30.
  - CNN Brasil (30/11): Atlético-MG 52 pontos; Santos depende só de si. Metrópoles (01/12): Santos 53 pontos; vitória garante.
  - Piranot (01/12): tabela após a 37ª rodada (Santos 53, Atlético-MG 52, RB Bragantino 50, Vasco 50).
  - Lance! (29/11) e Terra (28/11): G-7 pelo título do Palmeiras; 8ª vaga se o Grêmio for rebaixado.
  Divergência anotada: Metrópoles diz que o Galo precisa de DERROTA do Santos; pela pontuação (53 x 52) e pela Itatiaia basta o Santos não vencer.
  Fase (grupos ou preliminar) da vaga não é citada no vídeo: as fontes não fecham.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc046/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc046","linhas":["Quatro times, uma vaga na Libertadores. E tudo se decide nesta quarta.","O Santos tem cinquenta e três pontos, o Galo cinquenta e dois, Bragantino e Vasco, cinquenta.","O Santos só depende dele: se ganhar do Botafogo, a vaga é do Peixe.","O Galo precisa vencer o Bahia e torcer pro Santos não ganhar.","Bragantino e Vasco precisam vencer, ver o Santos perder e o Galo tropeçar.","Quem leva essa vaga? Comenta."],"escudos":["cam","rbb","vas","vit","flu","bot","gre"],"escudos_wiki":{"san":"Santos Futebol Clube","bah":"Esporte Clube Bahia"},"grade":"neutro","corte":2.3,"quando":"2026-12-01T20:45:00-03:00","clipes":{"0":{"buscas":[{"q":"soccer fans stadium","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:torcida","mixkit:estadio"]}},"cta":{"tipo":"seguir","fala":"Segue pra saber quem ficou com a vaga."},"publicar":{"titulo":"4 times, 1 vaga na Libertadores: quem leva? 👀 #brasileirao","descricao":"Santos (53 pontos), Atlético-MG (52), Bragantino (50) e Vasco (50) brigam pela vaga do 7º lugar na Libertadores na última rodada do Brasileirão, quarta (02/12), às 21h30: Santos x Botafogo, Bahia x Atlético-MG, Bragantino x Fluminense e Vasco x Vitória. O Santos garante a vaga se vencer. O Galo precisa vencer e que o Santos não vença. Bragantino e Vasco precisam vencer, torcer por derrota do Santos e por tropeço do Galo; entre os dois, os critérios de desempate também contam. Se o Grêmio for rebaixado, pode abrir mais uma vaga pelo Brasileirão.\n\nQuem leva? Comenta 👇\n\nFontes: Itatiaia (29/11), CNN Brasil (30/11), Piranot e Metrópoles (01/12); Terra (28/11). Pontuação após a 37ª rodada; horários podem mudar.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.","tags":["libertadores","brasileirão","rodada final","santos","atlético-mg","bragantino","vasco","resenha fc"],"comentario":"Quem leva a vaga: Santos, Galo, Bragantino ou Vasco? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[1,0.06,"pop",0.45],[2,0.06,"pop",0.45],[3,0.06,"pop",0.45],[4,0.06,"pop",0.45],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55],[0,0.5,"impacto",0.65],[1,0.5,"ding",0.5],[2,0.6,"torcida",0.45],[3,0.55,"ding",0.5],[4,0.6,"impacto",0.6]]}''')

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
