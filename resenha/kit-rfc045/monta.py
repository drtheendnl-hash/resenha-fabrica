#!/usr/bin/env python3
"""Short rfc045 — Goleiro pode fazer gol com a mão? (01/12/2026).
Fontes (conferidas em 01/12/2026):
  - The FA, Laws of the Game 2026-27 (IFAB), Law 10.1: "If the goalkeeper throws the ball directly into the opponents' goal, a goal kick is awarded."
  - Lance!, "O goleiro pode marcar gol em lançamento com as mãos?" (29/04/2026): não vale; tiro de meta para o adversário.
  - The FA, Law 16 (IFAB 2026-27): gol direto de tiro de meta só contra o adversário; no próprio gol, escanteio para o adversário.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc045/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc045","linhas":["Goleiro lança a bola com a mão e ela entra direto no outro gol. Vale? Não vale!","Está na regra da IFAB: lançamento do goleiro direto no gol adversário não conta.","O árbitro marca tiro de meta para o time que quase levou o gol.","Com o pé muda tudo: do tiro de meta, dá pra fazer gol direto no adversário.","Mas se o tiro de meta entrar direto no próprio gol, é escanteio para o rival.","Você sabia dessa? Comenta."],"escudos":[],"grade":"neutro","corte":2.3,"quando":"2026-12-01T11:30:00-03:00","clipes":{"0":{"buscas":[{"q":"goalkeeper football","exigir":["goalkeeper","football","soccer","goal"]}],"reserva":["mixkit:jogo","mixkit:gol"]}},"cta":{"tipo":"curtir","fala":"Aprendeu essa? Deixa o like, é de graça."},"publicar":{"titulo":"Goleiro pode fazer gol com a mão? 🧤🤔 #regrasdofutebol","descricao":"O goleiro pode fazer gol lançando a bola com a mão? Não: pela Regra 10 da IFAB, se o goleiro arremessar a bola direto no gol adversário, o árbitro marca tiro de meta. Já no tiro de meta, chutado, o gol direto no adversário vale (Regra 16); se a bola entrar direto no próprio gol, é escanteio para o adversário.\n\nVocê sabia? Comenta 👇\n\nFontes: The FA, Laws of the Game 2026-27 (IFAB), Regras 10 e 16; Lance! (29/04/2026), conferidos em 01/12/2026.\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.","tags":["regras do futebol","goleiro","gol de goleiro","ifab","arbitragem","tiro de meta","futebol","resenha fc"],"comentario":"Você sabia que gol de goleiro com a mão não vale? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[1,0.06,"pop",0.45],[2,0.06,"pop",0.45],[3,0.06,"pop",0.45],[4,0.06,"pop",0.45],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55],[0,0.78,"impacto",0.65],[1,0.7,"ding",0.5],[2,0.45,"ding",0.5],[3,0.6,"torcida",0.4],[4,0.65,"cartao",0.55]]}''')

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
