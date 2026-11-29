#!/usr/bin/env python3
"""Short rfc040 — O que o Inter precisa para escapar do Z4 (prévia de 29/11/2026).
Fontes: ESPN Brasil e ValorFinal (conferidas em 29/11/2026).
Motor v3 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc040/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc040","linhas":["O Internacional está no Z4 e a conta ficou apertada.","São trinta e oito pontos, três a menos que Corinthians, Grêmio e Mirassol.","Faltam só dois jogos: hoje, em casa, contra o Bragantino, e quarta, fora, contra o Cruzeiro.","Mesmo ganhando os dois, o Inter ainda depende de tropeço dos rivais, segundo a ESPN.","Os modelos de probabilidade apontam mais de noventa por cento de risco de queda.","Dá para o Inter escapar? Comenta."],"escudos":["int","rbb"],"escudos_wiki":{"cru":"Cruzeiro Esporte Clube"},"grade":"neutro","corte":2.3,"quando":"agora","clipes":{"0":{"buscas":[{"q":"soccer fans stadium","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:estadio","mixkit:torcida"]},"3":{"buscas":[{"q":"football goalkeeper","exigir":["goalkeeper","keeper","stadium"]}],"reserva":["mixkit:gol","mixkit:jogo"]}},"cta":{"tipo":"seguir","fala":"Quer acompanhar a rodada final? Segue o Resenha FC. É de graça e ajuda o canal."},"publicar":{"titulo":"O Inter está no Z4: dá para escapar? 😰 #internacional #brasileirao","descricao":"O Internacional está no Z4 do Brasileirão com 38 pontos, três a menos que Corinthians, Grêmio e Mirassol. Faltam dois jogos: hoje, em casa, contra o Bragantino, e quarta (02/12), fora, contra o Cruzeiro. Segundo a ESPN, mesmo vencendo os dois o time ainda depende de tropeço dos rivais.\n\nDá para o Inter escapar? Comenta 👇\n\nFontes: ESPN Brasil e ValorFinal (tabela e jogos conferidos em 29/11/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.","tags":["internacional","inter","brasileirão","rebaixamento","z4","rodada final","resenha fc"],"comentario":"Dá para o Inter escapar? 😰\nComenta!"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,0.7,"impacto",0.6],[1,0.06,"pop",0.45],[1,0.5,"impacto",0.55],[2,0.06,"pop",0.45],[2,0.5,"ding",0.55],[3,0.06,"pop",0.45],[3,0.5,"impacto",0.55],[4,0.06,"pop",0.45],[4,0.5,"ding",0.55],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

# créditos da descrição ficam curtos (decisão de 22/11/2026): usa a descrição do CFG como está
_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
