#!/usr/bin/env python3
"""Short rfc076 — River Plate 0 x 0 Rosario Central (4 x 2 pên.), final do Torneo Clausura argentino (12/12/2026, La Plata).
Fontes (conferidas em 12-13/12/2026, jogo encerrado, duas ou mais concordam):
  - 0 x 0 em 120 minutos, River 4 x 2 nos pênaltis, um gol anulado de cada lado (Almada e Copetti): Minuto Uno, La Gaceta, Terra.
  - Santiago Beltrán defendeu as cobranças de Campaz e Copetti: Minuto Uno, El Argentino Diario.
  - Almada converteu o pênalti decisivo: La Gaceta, El Argentino Diario. Borré perdeu a cobrança: El Intransigente, Terra.
  - Borré ex-Internacional: Terra. Di María joga no Rosario Central: La Nación, El Argentino Diario.
  - Almada ex-Botafogo (campeão da Libertadores 2024) e alvo do Flamengo antes de fechar com o River: Metrópoles, Folha de Pernambuco, Band.
  - Fotos: RedBoing, Minuto Uno, RTS Medios, Terra, La Nación.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O ex-Botafogo que o Flamengo queria acabou de decidir um título nos pênaltis.",
 "Thiago Almada bateu a última cobrança, e o River é campeão do Clausura argentino.",
 "Antes, cento e vinte minutos sem gol contra o Rosario Central, do Di María.",
 "Nos pênaltis, o goleiro Santiago Beltrán pegou duas cobranças do Central.",
 "O Borré, ex-Inter, perdeu a dele. Mesmo assim deu River: quatro a dois."
]
CFG = {
 "id": "rfc076",
 "linhas": LINHAS,
 "escudos": [],
 "escudos_wiki": {"riv": "Club Atlético River Plate"},
 "quando": "agora",
 "retratos": {"almada": {"materia": ["https://redboing.com/thiago-almada-penal-campeon-river-central/"], "exigir": ["almada"]}, "taca": {"materia": ["https://www.minutouno.com/deportes/river-campeon-del-torneo-clausura-2026-vencio-penales-rosario-central-n6355117", "https://www.lagaceta.com.ar/nota/1166805/deportes/river-vencio-penales-rosario-central-se-consagro-campeon-torneo-clausura.html", "https://www.analisisdigital.com.ar/deportes/2026/12/12/en-los-penales-river-le-gano-la-final-central-y-se-consagro-campeon", "https://elintransigente.com/2026/12/12/river-vencio-rosario-central-penales-consagro-campeon-clausura-2026/"], "exigir": ["river"]}, "dimaria": {"materia": ["https://rtsmedios.com.ar/river-le-gano-a-rosario-central-y-es-el-nuevo-campeon-del-torneo-clausura/"], "exigir": ["central"]}, "tensao": {"materia": ["https://www.terra.com.br/esportes/argentina/river-plate-vence-rosario-central-nos-penaltis-e-conquista-o-clausura-2026,1bf005a552cfacd37dcfdb6ec417e1ecscz59ml0.html", "https://elintransigente.com/2026/12/12/river-vencio-rosario-central-penales-consagro-campeon-clausura-2026/"], "exigir": ["river"]}, "festa": {"materia": ["https://www.lanacion.com.ar/deportes/futbol/river-campeon-con-argumentos-gano-el-titulo-que-mas-deseaba-y-necesitaba-nid12122026/", "https://www.lanacion.com.ar/deportes/futbol/river-vs-rosario-central-en-vivo-nid12122026/"], "exigir": ["river"]}},
 "clipes": {},
 "cta": {"tipo": "compartilhar", "fala": "Almada ou Di María no seu time? Comenta e manda pro amigo."},
 "publicar": {
  "titulo": "O ex-Botafogo que o Fla queria decidiu o título 😳 #river #shorts",
  "descricao": "Final do Torneo Clausura, em La Plata (12/12): River Plate 0 x 0 Rosario Central, com 4 x 2 para o River nos pênaltis. Santiago Beltrán defendeu duas cobranças e Thiago Almada fez o gol do título.\n\nAlmada ou Di María: quem você queria no seu time? Comenta 👇\n\nFontes: Minuto Uno, La Gaceta, Terra, El Argentino Diario, El Intransigente, La Nación, Metrópoles e Folha de Pernambuco.\nFotos: RedBoing, Minuto Uno, La Gaceta, RTS Medios, Terra e La Nación (imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": ["river plate", "thiago almada", "di maría", "rosario central", "botafogo", "flamengo", "resenha fc"],
  "comentario": "Almada ou Di María: quem você queria no seu time? 👇",
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.02, "impacto", 0.6], [0, 0.4, "pop", 0.5], [0, 1.2, "coracao", 0.55],
             [1, 0.06, "pop", 0.45], [1, 0.7, "ding", 0.55], [2, 0.06, "pop", 0.45], [2, 0.7, "ooh", 0.55],
             [3, 0.06, "pop", 0.45], [3, 0.7, "impacto", 0.55], [4, 0.06, "pop", 0.45], [4, 0.7, "impacto", 0.55],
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
