#!/usr/bin/env python3
"""Short rfc115 — Giro do mercado da bola 01/01/2027 (Túlio Eduardo/Botafogo, Viña/Flamengo, Crystopher). Edição raiz, trilha tensa.
Fontes (lidas em 01/01/2027, madrugada; todas 2026):
  - Túlio Eduardo (Chapecoense → Botafogo), OFICIAL em 30/12, atacante de 22 anos, contrato de quatro anos (até dez/2030): Tupi 30/12 19h11 (https://www.tupi.fm/esportes/botafogo-oficializa-a-contratacao-de-tulio-eduardo-destaque-da-chapecoense/); Lance 30/12 19h47 (https://www.lance.com.br/botafogo/botafogo-anuncia-tulio-eduardo-ex-chapecoense-como-reforco-para-2027.html). Valor (R$ 8 mi = multa rescisória) NÃO entra na fala.
  - Matías Viña (Cruzeiro → volta ao Flamengo), saída OFICIALIZADA pelo Cruzeiro em 29/12: Lance 29/12 (https://www.lance.com.br/futebol-nacional/cruzeiro-confirma-saida-de-matias-vina-que-volta-ao-flamengo.html); Gazeta Esportiva 29/12 (https://www.gazetaesportiva.com/times/cruzeiro/cruzeiro-oficializa-saida-de-vina-que-retorna-ao-flamengo/); Tupi (https://www.tupi.fm/esportes/cruzeiro-oficializa-saida-de-matias-vina-que-retorna-ao-flamengo/). A fala NÃO diz que o Flamengo já anunciou.
  - Crystopher (meia, dono Boavista-RJ, destaque do CRB em 2026), INTERESSE do Botafogo, SEM proposta oficial: Lance 28/12 11h31 (https://www.lance.com.br/botafogo/botafogo-intensifica-interesse-em-crystopher-destaque-do-crb-na-serie-b.html); TNH1 24/12 15h32 (https://www.tnh1.com.br/noticia/nid/botafogo-e-sport-entram-na-disputa-com-inter-por-crystopher-ex-crb/). Observação ao revisor: valores divergem entre as matérias (R$ 1,2 mi por 70%, R$ 1,3 mi, cerca de R$ 3 mi); a fala NÃO usa valores nem cita o Inter.
  - NÃO usados: Lucas Barbosa/Palmeiras (já no rfc096, sem fato novo), Gui Negão/Benedetti/Jair (rfc114), Klauss/Adson/André (rfc112), Mosquera/Vasco (fontes discordam: CNN e Itatiaia dizem assinado em 22/12; NetVasco de 29/12 diz que chega em 02/01 para assinar).
  - Fotos conferidas à mão em 01/01 (baixadas e vistas): Lance e Tupi (Túlio, arte oficial do Botafogo), Diário de Pernambuco 08/2026 (Túlio, Chapecoense), Tupi (Viña, treino do Flamengo). Crystopher SEM foto: a matéria do Lance não tem o nome no título (trava falha) e a do TNH1 é foto de dois jogadores; cena com clipe de banco + escudos.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem chega e quem volta no mercado da bola? Botafogo e Flamengo estão nas notícias.",
 "É oficial: o Botafogo anunciou o atacante Túlio Eduardo, de vinte e dois anos, ex-Chapecoense, com contrato até dezembro de dois mil e trinta.",
 "O Cruzeiro oficializou a saída do lateral Matías Viña, que volta ao Flamengo, segundo o Lance e a Gazeta Esportiva.",
 "E o Botafogo está de olho no meia Crystopher, destaque do CRB, segundo o Lance e o TNH1. Ainda não há proposta oficial."
]
CFG = {
 "escudos": ["bot", "fla"],
 "escudos_wiki": {"cha": "Associação Chapecoense de Futebol", "cru": "Cruzeiro Esporte Clube", "boa": "Boavista Sport Club"},
 "quando": "2027-01-01T10:30:00-03:00",
 "retratos": {
  "tl1": {"materia": ["https://www.lance.com.br/botafogo/botafogo-anuncia-tulio-eduardo-ex-chapecoense-como-reforco-para-2027.html"], "exigir": ["túlio", "tulio"]},
  "tl2": {"materia": ["https://www.tupi.fm/esportes/botafogo-oficializa-a-contratacao-de-tulio-eduardo-destaque-da-chapecoense/"], "exigir": ["túlio", "tulio"]},
  "vn1": {"materia": ["https://www.tupi.fm/esportes/cruzeiro-oficializa-saida-de-matias-vina-que-retorna-ao-flamengo/"], "exigir": ["viña", "vina"]},
  "tl3": {"materia": ["https://www.diariodepernambuco.com.br/esportes-dp/santa-cruz/2026/08/11721136-ex-santa-cruz-tulio-eduardo-vive-recomeco-na-carreira-apos-gol-na-serie-a.html"], "exigir": ["túlio", "tulio", "eduardo"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer goal net close up", "exigir": ["soccer", "football", "goal"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "pergunta", "fala": "Quem rende mais em dois mil e vinte e sete: Túlio Eduardo ou Viña? Comenta o nome aí."},
 "publicar": {
  "titulo": "Mercado da bola 01/01: Túlio Eduardo, Viña e Crystopher 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (01/01/2027): o Botafogo anunciou oficialmente o atacante Túlio Eduardo, ex-Chapecoense, com contrato até dezembro de 2030; o Cruzeiro oficializou a saída do lateral Matías Viña, que volta ao Flamengo (segundo Lance e Gazeta Esportiva); e o Botafogo está de olho no meia Crystopher, destaque do CRB, ainda sem proposta oficial (segundo Lance e TNH1).\n\nQuem rende mais em 2027: Túlio Eduardo ou Viña? Comenta o nome 👇\n\nFontes: Lance!, Super Rádio Tupi, Gazeta Esportiva e TNH1 (24 a 30/12/2026).\nFotos: Lance! e Super Rádio Tupi (Divulgação/Botafogo), Diário de Pernambuco e Super Rádio Tupi (foto de arquivo do Flamengo), imagens ilustrativas, créditos nas matérias.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #botafogo #flamengo #shorts",
  "tags": ["mercado da bola", "túlio eduardo botafogo", "matías viña", "crystopher", "resenha fc"],
  "comentario": "Quem rende mais em 2027: Túlio Eduardo ou Viña? Comenta o nome 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc115"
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
