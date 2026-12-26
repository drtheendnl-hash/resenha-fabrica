#!/usr/bin/env python3
"""Short rfc105 — QUIZ de 4 fotos: maior artilheiro do Corinthians no século XXI (Yuri Alberto, 87 gols). Edição tv, trilha meme.
Fontes (conferidas em 26/12/2026, madrugada):
  - Yuri Alberto, 87 gols, maior artilheiro do Corinthians no século; saída em 4 de janeiro (de 2027): CNN Brasil 21/12 (https://www.cnnbrasil.com.br/esportes/futebol/corinthians/de-saida-do-corinthians-yuri-alberto-e-o-maior-artilheiro-do-clube-no-seculo-veja-numeros/; cita Romero 67, Jô 65, Dentinho 55, Guerrero 54); ABC do ABC 21/12 (https://abcdoabc.com.br/yuri-alberto-se-despede-como-maior-artilheiro/; ranking: Yuri 87, Romero 67, Jô 65, Dentinho 55, Guerrero 54). As duas concordam em 87, 67, 65 e em 4 de janeiro.
  - Observação ao revisor: o texto da ABC diz "Romero e João, 67 cada" mas a lista dela e a CNN dão Jô 65: usei 65. Jogos (248 x 246) e início da passagem (2022 x 2023) divergem: NÃO usados.
  - Guerrero entra só como alternativa do quiz, sem número na tela. Fotos de matérias do Lance (Romero, Jô, Guerrero) são só ilustração de quem é cada alternativa.
  - Assunto já tocado no rfc083 (Yuri Alberto, saída do Corinthians) mas aqui o fato novo é o ranking de artilharia do século.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem é o maior artilheiro do Corinthians neste século? Você tem cinco segundos.",
 "Tempo! Foi o Yuri Alberto, que está de saída.",
 "Ele fez oitenta e sete gols e passou o Romero, com sessenta e sete, e o Jô, com sessenta e cinco.",
 "O Yuri fica no Corinthians só até o dia quatro de janeiro."
]
CFG = {
 "escudos": [],
 "quando": "2026-12-26T18:30:00-03:00",
 "retratos": {
  "yu": {"materia": ["https://www.cnnbrasil.com.br/esportes/futebol/corinthians/de-saida-do-corinthians-yuri-alberto-e-o-maior-artilheiro-do-clube-no-seculo-veja-numeros/"], "exigir": ["yuri"], "q": "Yuri Alberto Corinthians"},
  "yu2": {"materia": ["https://abcdoabc.com.br/yuri-alberto-se-despede-como-maior-artilheiro/"], "exigir": ["yuri"]},
  "ro": {"materia": ["https://www.lance.com.br/corinthians/romero-assume-a-artilharia-isolada-do-corinthians-no-seculo-xxi.html"], "exigir": ["romero"], "q": "Ángel Romero Corinthians"},
  "jo": {"materia": ["https://www.lance.com.br/corinthians/jo-foi-artilheiro-do-corinthians-em-tres-das-ultimas-cinco-temporadas.html", "https://dol.com.br/esporte/esporte-brasil/660074/jo-e-o-novo-artilheiro-do-corinthians-no-seculo-21?d=1"], "exigir": ["jô"], "q": "Jô Corinthians"},
  "gu": {"materia": ["https://www.lance.com.br/corinthians/cinco-anos-guerrero-levou-mundial-japao.html"], "exigir": ["guerrero"], "q": "Paolo Guerrero Corinthians"}
 },
 "clipes": {
  "2": {"buscas": [{"q": "soccer ball goal net", "exigir": ["ball", "goal", "soccer", "football"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]},
  "3": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]}
 },
 "cta": {"tipo": "todos", "fala": "Você acertou de primeira? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Maior artilheiro do Corinthians no século: você sabe quem é? 🤔 #corinthians",
  "descricao": "Quiz: Yuri Alberto, que deixa o Corinthians em 4 de janeiro, é o maior artilheiro do clube no século, com 87 gols. Na sequência vêm Romero (67) e Jô (65).\n\nVocê acertou? Comenta 👇\n\nFontes: CNN Brasil e ABC do ABC (21/12/2026).\nFotos: CNN Brasil, ABC do ABC e Lance! (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos de banco.\n\n#corinthians #yurialberto #quiz #shorts",
  "tags": ["corinthians", "yuri alberto", "quiz", "artilheiro", "resenha fc"],
  "comentario": "Você acertou de primeira? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc105"
}
CFG["linhas"] = LINHAS

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
