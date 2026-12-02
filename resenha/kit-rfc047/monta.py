#!/usr/bin/env python3
"""Short rfc047 — Final da Copa do Brasil em jogo único pela 1ª vez (02/12/2026).
Fontes (conferidas em 02/12/2026):
  - GCMais (01/12/2026): final Palmeiras x Grêmio, domingo 06/12, Mané Garrincha; jogo único, 1ª vez em 38 edições.
  - CNN Brasil (08/11/2026): final Palmeiras x Grêmio, jogo único, Brasília, 06/12.  Agora RN (01/12): data 06/12.
  - GCMais (01/12), Agora RN (01/12) e FiiBrasil (30/11): Grêmio 18º com 41 pontos; precisa vencer o Mirassol, quarta 02/12 às 21h30, pra escapar.
  Horário da final (16h, só GCMais; CNN diz indefinido) NÃO entra no vídeo. Prorrogação/pênaltis não citados: fontes não fecham.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc047/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc047","linhas":["Pela primeira vez, a final da Copa do Brasil vai ser em jogo único.","Palmeiras e Grêmio decidem o título neste domingo, em Brasília, no Mané Garrincha.","Foram trinta e oito edições com ida e volta. Dessa vez, é uma partida só.","E o Grêmio ainda tem um jogo antes: hoje, às vinte e uma e trinta, precisa vencer o Mirassol pra escapar do rebaixamento.","Pode cair na quarta e ser campeão no domingo?","Quem leva o título? Comenta."],"escudos":["pal","gre"],"escudos_wiki":{"mir":"Mirassol Futebol Clube"},"grade":"neutro","corte":2.3,"quando":"2026-12-02T11:30:00-03:00","clipes":{"0":{"buscas":[{"q":"soccer fans stadium","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:torcida","mixkit:estadio"]}},"cta":{"tipo":"seguir","fala":"Segue pra acompanhar a final no domingo."},"publicar":{"titulo":"Final da Copa do Brasil em JOGO ÚNICO pela 1ª vez 🏆 #copadobrasil","descricao":"Pela primeira vez em 38 edições, a final da Copa do Brasil será decidida em um único jogo: Palmeiras x Grêmio, domingo (06/12), no Mané Garrincha, em Brasília. Antes disso, o Grêmio (18º, 41 pontos após a 37ª rodada) encara o Mirassol hoje (02/12), às 21h30, na última rodada do Brasileirão, e precisa vencer para escapar do rebaixamento.\n\nQuem leva o título? Comenta 👇\n\nFontes: GCMais (01/12/2026), CNN Brasil, Agora RN (01/12/2026) e FiiBrasil (30/11/2026). Horários e jogos podem mudar.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos do Pixabay e do Mixkit.","tags":["copa do brasil","final","palmeiras","grêmio","jogo único","mané garrincha","resenha fc"],"comentario":"Quem leva a Copa do Brasil: Palmeiras ou Grêmio? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[1,0.06,"pop",0.45],[1,0.6,"ding",0.5],[2,0.06,"pop",0.45],[2,0.6,"impacto",0.55],[3,0.06,"pop",0.45],[3,0.8,"impacto",0.6],[4,0.06,"pop",0.45],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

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
