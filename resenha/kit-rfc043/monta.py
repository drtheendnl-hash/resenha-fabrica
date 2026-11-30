#!/usr/bin/env python3
"""Short rfc043 — Palmeiras campeão da Libertadores e a agenda da semana (rascunho de 29/11/2026, publicação prevista 30/11).
Fontes (conferidas em 29/11/2026):
  - Metrópoles (29/11/2026) e Nosso Palestra (29/11/2026): título da Libertadores em 28/11, Palmeiras 1 x 0 Estudiantes, em Montevidéu;
    final da Copa do Brasil, Palmeiras x Grêmio, 06/12, 16h, Mané Garrincha; estreia na Copa Intercontinental, 09/12, 14h, contra o Toluca, em Doha.
  - Flashscore e Metrópoles (tabela da 38ª rodada, divulgada em 06/11/2026): Palmeiras x Coritiba, quarta-feira 02/12, 21h30, Nubank Parque.
EXPERIMENTO DE RISCO ACEITO PELO JONATAN (29/11/2026): este é o único Short com clipes externos (resenha/kit-rfc043/externos/, até ~2 s atrás dos
gráficos). Os demais usam só bancos de licença segura. Comparar entrega, retenção e eventuais reivindicações de direitos com os outros vídeos.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc043/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc043","linhas":["O Palmeiras acabou de ser campeão da Libertadores, e a semana de decisões está só começando.","No sábado, em Montevidéu, o Verdão venceu o Estudiantes por um a zero e levou o quarto título da Libertadores.","Na quarta-feira, às vinte e uma e trinta, tem Coritiba, no Nubank Parque, pela última rodada do Brasileirão.","No domingo, seis de dezembro, às dezesseis horas, é a final da Copa do Brasil contra o Grêmio, no Mané Garrincha.","E na quarta seguinte, dia nove, o Palmeiras estreia na Copa Intercontinental contra o Toluca, em Doha.","Qual título vem agora? Comenta."],"escudos":["pal","gre"],"escudos_wiki":{"est":"Estudiantes de La Plata","cur":"Coritiba Foot Ball Club","tol":"Deportivo Toluca"},"grade":"neutro","corte":2.0,"quando":"2026-11-30T09:00:00-03:00","externos":{"0":[{"arq":"FESTA DO TETRA","pct":0.3,"dur":3},{"arq":"O MOMENTO DA ENTREGA","pct":0.55,"dur":3}],"1":[{"arq":"O MOMENTO DA ENTREGA","pct":0.25,"dur":3},{"arq":"FESTA DO TETRA","pct":0.6,"dur":3}],"3":[{"arq":"ABEL ENTRA NO MODO IRADO","pct":0.4,"dur":3},{"arq":"ATLÉTICO-MG 1 X 1 GRÊMIO","pct":0.45,"dur":3},{"arq":"SANTOS 0 X 2 GRÊMIO","pct":0.5,"dur":3}],"5":[{"arq":"FESTA DO TETRA","pct":0.8,"dur":3}]},"clipes":{"0":{"buscas":[{"q":"soccer fans stadium","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:torcida","mixkit:estadio"]},"1":{"buscas":[],"reserva":["mixkit:estadio","mixkit:torcida"]},"3":{"buscas":[],"reserva":["mixkit:estadio","mixkit:jogo"]},"5":{"buscas":[{"q":"football stadium night","exigir":["stadium","football","soccer"]}],"reserva":["mixkit:estadio","mixkit:jogo"]}},"cta":{"tipo":"compartilhar","fala":"Manda pro amigo palmeirense. É de graça e ajuda o canal."},"publicar":{"titulo":"Palmeiras campeão da Libertadores e a semana não acabou 🏆 #palmeiras","descricao":"O Palmeiras venceu o Estudiantes por 1 a 0, em Montevidéu, e conquistou o quarto título da Libertadores (28/11). A agenda que vem aí: quarta (02/12), 21h30, Palmeiras x Coritiba, no Nubank Parque, pela última rodada do Brasileirão; domingo (06/12), 16h, final da Copa do Brasil contra o Grêmio, no Mané Garrincha; quarta (09/12), 14h, estreia na Copa Intercontinental contra o Toluca, em Doha.\n\nQual título vem agora? Comenta 👇\n\nFontes: Metrópoles e Nosso Palestra (29/11/2026); Flashscore e Metrópoles (tabela da 38ª rodada, divulgada em 06/11/2026). Datas e horários conferidos em 29/11/2026 e podem mudar.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos.","tags":["palmeiras","libertadores","copa do brasil","intercontinental","brasileirão","verdão","resenha fc"],"comentario":"Qual título vem agora: Copa do Brasil ou Intercontinental? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,0.9,"impacto",0.6],[1,0.06,"pop",0.45],[1,0.5,"torcida",0.45],[1,2.2,"impacto",0.6],[1,3.4,"ding",0.5],[2,0.06,"pop",0.45],[2,1.4,"ding",0.5],[3,0.06,"pop",0.45],[3,1.4,"ding",0.5],[3,2.8,"impacto",0.55],[4,0.06,"pop",0.45],[4,1.4,"ding",0.5],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
