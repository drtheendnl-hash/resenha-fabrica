#!/usr/bin/env python3
"""Short rfc041 — Quarta decide tudo: a rodada final e o Z4 (rascunho de 29/11/2026).
Fontes: ValorFinal (jogos e horários da 38ª rodada, atualizado em 29/11/2026) e 365Scores (cenários do rebaixamento, 29/11/2026).
A pontuação do cena.html (TAB) reflete a tabela após a 37ª rodada (29/11/2026).
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc041/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc041","linhas":["Quarta-feira decide tudo: dez jogos ao mesmo tempo e duas vagas no Z4 ainda em aberto.","Cinco clubes brigam para não cair: Botafogo, Corinthians, Grêmio, Mirassol e Internacional.","O jogo-chave é o duelo direto entre Grêmio e Mirassol.","O Corinthians visita o Remo, o Botafogo pega o Santos e o Inter encara o Cruzeiro.","Todos entram em campo às vinte e uma e trinta, então ninguém vai poder esperar o resultado do rival.","Quem escapa do Z4? Comenta."],"escudos":["int","cor","gre","bot"],"escudos_wiki":{"cru":"Cruzeiro Esporte Clube","mir":"Mirassol Futebol Clube","rem":"Clube do Remo","san":"Santos Futebol Clube"},"grade":"neutro","corte":2.3,"quando":"2026-12-02T09:00:00-03:00","clipes":{"0":{"buscas":[{"q":"soccer fans stadium","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:estadio","mixkit:torcida"]},"4":{"buscas":[{"q":"football stadium night","exigir":["stadium","football","soccer"]}],"reserva":["mixkit:torcida","mixkit:jogo"]}},"cta":{"tipo":"compartilhar","fala":"Manda pro amigo que torce por um desses cinco. É de graça e ajuda o canal."},"publicar":{"titulo":"Quarta decide tudo: quem escapa do Z4? 😬 #brasileirao","descricao":"Na quarta-feira (02/12), às 21h30, os 10 jogos da 38ª e última rodada do Brasileirão começam juntos. Remo e Chapecoense já estão rebaixados; restam duas vagas no Z4 e cinco clubes na briga: Corinthians (44 pontos), Mirassol (44), Botafogo (43), Internacional (41) e Grêmio (41). Os jogos que importam: Grêmio x Mirassol, Remo x Corinthians, Santos x Botafogo e Cruzeiro x Internacional.\n\nQuem escapa? Comenta 👇\n\nFontes: ValorFinal, 365Scores e NC News (conferidos em 29/11/2026; pontuação após a 37ª rodada, horários e jogos podem mudar).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.","tags":["brasileirão","rodada final","z4","rebaixamento","grêmio","mirassol","corinthians","botafogo","internacional","resenha fc"],"comentario":"Quem escapa do Z4? Comenta o seu palpite 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,0.9,"impacto",0.6],[1,0.06,"pop",0.45],[1,1.2,"ding",0.5],[1,2.6,"impacto",0.55],[2,0.06,"pop",0.45],[2,0.6,"impacto",0.6],[3,0.06,"pop",0.45],[3,1.0,"ding",0.5],[3,2.0,"ding",0.5],[3,3.0,"ding",0.5],[4,0.02,"subida",0.5],[4,1.6,"impacto",0.6],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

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
