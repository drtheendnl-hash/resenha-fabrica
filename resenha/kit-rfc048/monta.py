#!/usr/bin/env python3
"""Short rfc048 — Botafogo e Inter rebaixados na última rodada (02/12/2026).
Fontes (conferidas em 02/12/2026, jogos encerrados):
  - Santos 4x0 Botafogo (3 de Cebolinha; 4º rebaixamento do Botafogo): Metrópoles e Gazeta Esportiva.
  - Cruzeiro 3x2 Internacional (virada): Gazeta Esportiva, Metrópoles, A Tarde. 2ª queda do Inter: A Tarde e Leouve.
  - Grêmio 1x0 Mirassol (ambos ficam): Placar, O Povo, Metrópoles.
  - Remo 0x3 Corinthians: Gazeta Esportiva e Lance.
  - Rebaixados Botafogo, Inter, Remo, Chapecoense: Conecta Piauí; Metrópoles.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc048/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc048","linhas":["Dois gigantes caíram para a Série B na mesma noite.","O Botafogo levou quatro a zero do Santos, três gols do Cebolinha, e caiu pela quarta vez.","O Inter saiu na frente, mas tomou a virada do Cruzeiro, três a dois, e caiu pela segunda vez.","O Grêmio fez um a zero no Mirassol e se salvou. O Mirassol também ficou.","O Corinthians venceu o Remo por três a zero. Remo e Chapecoense completam os rebaixados.","Qual queda te chocou mais? Comenta."],"escudos":["bot","int","gre","cor"],"escudos_wiki":{"san":"Santos Futebol Clube","cru":"Cruzeiro Esporte Clube","mir":"Mirassol Futebol Clube","rem":"Clube do Remo","cha":"Associação Chapecoense de Futebol"},"grade":"vermelho","corte":2.3,"quando":"agora","clipes":{"0":{"buscas":[{"q":"football stadium night","exigir":["stadium","football","soccer"]}],"reserva":["mixkit:estadio","mixkit:torcida"]}},"cta":{"tipo":"compartilhar","fala":"Manda pro amigo que torce pra um desses. É de graça."},"publicar":{"titulo":"Botafogo e Inter REBAIXADOS na mesma noite 😱 #brasileirao","descricao":"Última rodada do Brasileirão 2026 (02/12): Santos 4 x 0 Botafogo e Cruzeiro 3 x 2 Internacional rebaixam os dois. É a quarta queda do Botafogo e a segunda do Inter. Grêmio (1 x 0 no Mirassol), Mirassol e Corinthians (3 x 0 no Remo) ficam na Série A. Remo e Chapecoense completam os rebaixados.\n\nQual queda te chocou mais? Comenta 👇\n\nFontes: Metrópoles, Gazeta Esportiva, A Tarde, Lance, Placar e Conecta Piauí (02/12/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.","tags":["brasileirão","rebaixamento","botafogo","internacional","grêmio","corinthians","série b","resenha fc"],"comentario":"Qual queda te chocou mais: Botafogo ou Inter? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,1.2,"impacto",0.6],[1,0.06,"pop",0.45],[1,0.7,"impacto",0.6],[2,0.06,"pop",0.45],[2,0.7,"impacto",0.6],[3,0.06,"pop",0.45],[3,0.8,"ding",0.5],[4,0.06,"pop",0.45],[4,0.8,"ding",0.5],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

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
