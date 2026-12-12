#!/usr/bin/env python3
"""Short rfc072 — Vasco 3 x 1 Atlético-MG, campeão da Supercopa do Brasil Sub-20 (11/12/2026, São Januário).
Fontes (conferidas em 11/12/2026, jogo encerrado):
  - Placar final 3 x 1, São Januário, três gols de Andrey Fernandes (dois no 1º tempo, um de pênalti no 2º) e gol de Índio pro Galo: CBF, O Tempo, Lance, NetVasco.
    (Minuto do 1º gol divergente: CBF/O Tempo 20', NetVasco 8'; o vídeo não cita minutos.)
  - Segunda Supercopa Sub-20 do Vasco (a primeira em 2020, também contra o Atlético): CBF e O Tempo.
  - Vaga inédita na Libertadores Sub-20 de 2027: CBF e Lance.
  - Andrey Fernandes é maior de idade (18 anos, nascido em 2008): Terra (08/05/2026).
  - Fotos: Lance (Dikran Sahagian/Vasco e outra do atacante), SuperVasco, CBF (só o recorte do estádio e da taça, sem rostos, por ser categoria de base) e Wikimedia Commons.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Três gols numa final. Guarda esse nome: Andrey Fernandes, do Vasco.",
 "Hoje, em São Januário, ele marcou duas vezes contra o Atlético Mineiro ainda no primeiro tempo.",
 "No segundo, fez o terceiro, de pênalti. O Índio descontou pro Galo, mas parou por aí.",
 "Três a um. O Vasco é campeão da Supercopa sub vinte pela segunda vez.",
 "E ainda leva uma vaga inédita na Libertadores sub vinte do ano que vem.",
]
CFG = {
 "id": "rfc072",
 "linhas": LINHAS,
 "escudos": ["vas", "cam"],
 "escudos_wiki": {},
 "quando": "agora",
 "retratos": {
  "final": {"materia": ["https://www.lance.com.br/vasco/com-show-de-andrey-fernandes-vasco-vence-atletico-mg-e-conquista-a-supercopa-sub-20.html"], "exigir": ["andrey"]},
  "gols":  {"materia": ["https://www.lance.com.br/vasco/conheca-andrey-fernandes-destaque-do-sub-20-do-vasco.html"], "exigir": ["andrey"]},
  "perfil": {"materia": ["https://www.supervasco.com/noticias/sub-20-numeros-de-andrey-fernandes-no-brasileirao-2026-461534.html"], "exigir": ["andrey"]},
  "taca":  {"materia": ["https://www.cbf.com.br/futebol-brasileiro/noticias/supercopa-sub20/a/com-tres-gols-de-andrey-fernandes-vasco-e-campeao-da-supercopa-sub-20-2026"], "exigir": ["vasco"]},
 },
 "fotos_banco": {"sj": {"fonte": "commons", "q": "Estádio de São Januário"}},
 "clipes": {},
 "cta": {"tipo": "seguir", "fala": "O Andrey já merece vaga no time principal? Comenta e segue o canal."},
 "publicar": {
  "titulo": "3 gols na final: Andrey dá o título ao Vasco 😱 #vasco",
  "descricao": "Supercopa do Brasil Sub-20: Vasco 3 x 1 Atlético-MG, em São Januário (11/12). Andrey Fernandes fez os três do Vasco (um de pênalti) e Índio marcou pro Galo. É a segunda Supercopa Sub-20 do Vasco, com vaga inédita na Libertadores Sub-20 de 2027.\n\nO Andrey já merece vaga no time principal? Comenta 👇\n\nFontes: CBF, O Tempo, Lance e NetVasco (11/12).\nFotos: Lance (Dikran Sahagian/Vasco), SuperVasco, CBF (Rafael Ribeiro) e Wikimedia Commons (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["vasco", "andrey fernandes", "supercopa sub-20", "atlético-mg", "base", "resenha fc"],
  "comentario": "O Andrey já merece vaga no time principal? Comenta 👇",
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.02, "vineboom", 0.5], [0, 0.4, "pop", 0.5], [0, 1.2, "impacto", 0.6],
             [1, 0.06, "pop", 0.45], [1, 0.7, "ding", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "impacto", 0.55],
             [3, 0.06, "pop", 0.45], [3, 0.7, "ding", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "impacto", 0.55],
             [5, 0.06, "pop", 0.45], [5, 0.7, "impacto", 0.55]],
}

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
