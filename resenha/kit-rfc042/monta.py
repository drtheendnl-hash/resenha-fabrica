#!/usr/bin/env python3
"""Short rfc042 — Regra do tiro de meta (teste do motor v3.1, rascunho de 29/11/2026).
Fonte: The FA, "Law 16 – The Goal Kick" (Regras do Jogo da IFAB 2026-27), conferido em 29/11/2026:
  - a bola está em jogo quando é chutada e se move claramente;
  - o tiro pode ser dado de qualquer ponto da área do gol;
  - os adversários devem estar fora da área até a bola entrar em jogo;
  - se um adversário que está na área tocar/disputar a bola antes de ela tocar outro jogador, o tiro é repetido.
Teste do banco de fotos (bancos.py): a cena final usa foto do Commons (licença conferida) se houver.
Motor v3.1 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc042/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc042","linhas":["Tiro de meta: a bola precisa sair da área antes de alguém tocar nela? Não precisa.","Pela regra, a bola entra em jogo assim que é chutada e se move claramente.","Por isso o goleiro pode tocar curto para o zagueiro, ali mesmo, dentro da área.","Os adversários precisam estar fora da área até a bola entrar em jogo.","Se um rival ainda estava lá e toca na bola antes de outro jogador, o tiro é repetido.","Você sabia dessa regra? Comenta."],"escudos":[],"fotos_banco":{"bgq":{"fonte":"commons","q":"football stadium night"}},"grade":"neutro","corte":2.3,"quando":"2026-12-03T09:00:00-03:00","clipes":{"0":{"buscas":[{"q":"goalkeeper football","exigir":["goalkeeper","football","soccer","goal"]}],"reserva":["mixkit:jogo","mixkit:estadio"]}},"cta":{"tipo":"compartilhar","fala":"Manda pro amigo que ainda acha que precisa sair da área. É de graça e ajuda o canal."},"publicar":{"titulo":"Tiro de meta: a bola precisa sair da área? 🤔 #regrasdofutebol","descricao":"Pelas Regras do Jogo da IFAB (Regra 16), a bola está em jogo assim que é chutada e se move claramente: não precisa sair da área. O goleiro pode tocar curto para o zagueiro, e os adversários devem ficar fora da área até a bola entrar em jogo. Se um rival que estava na área tocar na bola antes de outro jogador, o tiro é repetido.\n\nVocê sabia? Comenta 👇\n\nFonte: The FA, Law 16 – The Goal Kick (IFAB 2026-27), conferido em 29/11/2026.\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipe ilustrativo do Pixabay ou do Mixkit.","tags":["regras do futebol","tiro de meta","ifab","regra 16","goleiro","futebol","resenha fc"],"comentario":"Você sabia que a bola não precisa sair da área? Comenta 👇"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,3.1,"impacto",0.65],[1,0.06,"pop",0.45],[1,1.8,"pop",0.5],[1,2.9,"ding",0.5],[2,0.06,"pop",0.45],[2,1.5,"pop",0.5],[2,3.2,"ding",0.55],[3,0.06,"pop",0.45],[3,1.2,"pop",0.4],[3,2.6,"ding",0.45],[4,0.06,"pop",0.45],[4,1.6,"pop",0.5],[4,3.0,"cartao",0.6],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
