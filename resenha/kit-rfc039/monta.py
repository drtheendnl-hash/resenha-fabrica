#!/usr/bin/env python3
"""Short rfc039 — Corinthians, Grêmio e Mirassol empatados com 41 pontos na briga contra o Z4 (prévia de 29/11/2026).
Fontes: ESPN Brasil e ValorFinal (conferidas em 29/11/2026).
Motor v3 do Resenha FC. Uso (workflow resenha-v3.yml): python main/resenha/kit-rfc039/monta.py <etapa>
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{"id":"rfc039","linhas":["Corinthians, Grêmio e Mirassol têm os mesmos quarenta e um pontos na tabela.","O Corinthians é o décimo quinto, o Grêmio o décimo sexto e o Mirassol o décimo sétimo.","Chapecoense e Remo já estão rebaixados, então só restam duas vagas no Z4.","Hoje, às dezoito e trinta, tem Corinthians contra Grêmio e Mirassol contra Athletico Paranaense.","Faltam só dois jogos para cada um: o de hoje e a rodada final, na quarta.","Quem escapa dessa? Comenta."],"escudos":["cor","gre"],"escudos_wiki":{"mir":"Mirassol Futebol Clube","cap":"Club Athletico Paranaense"},"grade":"neutro","corte":2.3,"quando":"agora","clipes":{"0":{"buscas":[{"q":"soccer stadium fans","exigir":["stadium","fans","crowd","supporters"]}],"reserva":["mixkit:estadio","mixkit:torcida"]},"3":{"buscas":[{"q":"football stadium night","exigir":["stadium"]}],"reserva":["mixkit:jogo","mixkit:bola"]}},"cta":{"tipo":"compartilhar","fala":"Manda esse vídeo pro amigo que sofre com o time. É de graça e ajuda o canal."},"publicar":{"titulo":"Corinthians, Grêmio e Mirassol: 41 pontos e a queda em jogo 😬 #brasileirao","descricao":"Corinthians, Grêmio e Mirassol estão empatados com 41 pontos na briga contra o rebaixamento do Brasileirão. Chapecoense e Remo já caíram, e restam duas vagas no Z4. Hoje, às 18h30, tem Corinthians x Grêmio e Mirassol x Athletico-PR; a rodada final é na quarta (02/12).\n\nQuem escapa dessa? Comenta 👇\n\nFontes: ESPN Brasil e ValorFinal (tabela e jogos conferidos em 29/11/2026).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos do Pixabay e do Mixkit.","tags":["brasileirão","rebaixamento","corinthians","grêmio","mirassol","z4","rodada final","resenha fc"],"comentario":"Quem escapa dessa? 😬\nComenta o seu palpite!"},"efeitos":[[0,0.02,"vineboom",0.5],[0,0.4,"pop",0.5],[0,0.7,"impacto",0.6],[1,0.06,"pop",0.45],[1,0.5,"impacto",0.55],[2,0.06,"pop",0.45],[2,0.5,"ding",0.55],[3,0.06,"pop",0.45],[3,0.5,"impacto",0.55],[4,0.06,"pop",0.45],[4,0.5,"ding",0.55],[5,0.06,"pop",0.45],[5,0.5,"impacto",0.55]]}''')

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
