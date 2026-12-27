#!/usr/bin/env python3
"""Short rfc106 — Giro do mercado da bola 27/12/2026 (Kanu/São Paulo, Lyncon/Inter, Nuno Moreira/Santos Laguna). Edição jornal, trilha tensa.
Fontes (conferidas em 27/12/2026, madrugada; todas 2026):
  - Kanu (Bahia → São Paulo), contrato de duas temporadas, nada assinado nem oficial: Lance 24/12 (https://www.lance.com.br/sao-paulo/sao-paulo-encaminha-contratacao-de-kanu-zagueiro-do-bahia.html, Gabriel Sá); Bahia Notícias 24/12 (https://www.bahianoticias.com.br/esportes/bahia/34397-bahia-encaminha-transferencia-do-zagueiro-kanu-para-o-sao-paulo); Imirante 24/12 (https://m.imirante.com/esporte/brasil/2026/12/24/paulo-encaminha-contratacao-zagueiro-kanu-bahia); A Tarde 24/12 (https://atarde.com.br/esportes/ecbahia/kanu-fica-perto-de-deixar-o-bahia-apos-quatro-anos-saiba-destino-1413740). As quatro concordam: negociação avançada, bases salariais acertadas, 2 temporadas. Sem valores na fala.
  - Lyncon (Vasco → Internacional), empréstimo até o fim de 2027, sem assinatura noticiada: Lance 25/12 (https://www.lance.com.br/vasco/vasco-encaminha-emprestimo-de-lyncon-ao-internacional-ate-o-fim-de-2027.html, Lucas Collar); Itatiaia 25/12 (https://www.itatiaia.com.br/esportes/futebol/mercado-da-bola/internacional-encaminha-a-contratacao-de-zagueiro-lyncon-do-vasco/). Observação ao revisor: o Lance diz contrato dele com o Vasco até dez/2027; a Itatiaia diz "até o fim do ano" e prorrogável; a fala usa só "empréstimo até o fim de 2027" e "encaminhou".
  - Nuno Moreira (Vasco → Santos Laguna, México): Lance 15/12 (https://www.lance.com.br/vasco/clube-mexicano-negocia-com-meia-estrangeiro-do-vasco.html, Venê Casagrande); Netvasco 18/12 (cita ESPN, "próximo de concluir") e 22/12 (cita ge, "sem acerto"); Record México 21/12 (acordo, falta vaga de estrangeiro); SpaceMoney 27/12 (acerto entre clubes, falta burocracia). Observação ao revisor: as fontes divergem se já há acerto, e nos valores (1,5 a 5 mi de euros); a fala diz só "negocia" e "sem anúncio oficial", sem valor.
  - NÃO usados: valores, salários, datas de exame, Jair (destino só no SpaceMoney), Samuel Xavier e Dieguinho (uma fonte só).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem mexe no mercado da bola hoje? São Paulo, Inter e Vasco estão no centro das notícias deste domingo.",
 "O São Paulo encaminhou a contratação do zagueiro Kanu, do Bahia, por duas temporadas. Ainda não foi assinado.",
 "O Inter encaminhou o empréstimo do zagueiro Lyncon, do Vasco, até o fim de dois mil e vinte e sete, segundo o Lance e a Itatiaia.",
 "E o Vasco negocia a venda do meia Nuno Moreira ao Santos Laguna, do México. Ainda sem anúncio oficial."
]
CFG = {
 "escudos": ["sao", "vas", "int"],
 "escudos_wiki": {"bah": "Esporte Clube Bahia", "sla": "Club Santos Laguna"},
 "quando": "2026-12-27T10:30:00-03:00",
 "retratos": {
  "ka1": {"materia": ["https://www.lance.com.br/sao-paulo/sao-paulo-encaminha-contratacao-de-kanu-zagueiro-do-bahia.html"], "exigir": ["kanu"]},
  "ka2": {"materia": ["https://m.imirante.com/esporte/brasil/2026/12/24/paulo-encaminha-contratacao-zagueiro-kanu-bahia", "https://atarde.com.br/esportes/ecbahia/kanu-fica-perto-de-deixar-o-bahia-apos-quatro-anos-saiba-destino-1413740"], "exigir": ["kanu"]},
  "ly1": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/mercado-da-bola/internacional-encaminha-a-contratacao-de-zagueiro-lyncon-do-vasco/"], "exigir": ["lyncon"]},
  "ly2": {"materia": ["https://www.lance.com.br/vasco/vasco-encaminha-emprestimo-de-lyncon-ao-internacional-ate-o-fim-de-2027.html"], "exigir": ["lyncon"]},
  "nu1": {"materia": ["https://netvasco.com.br/n/398793/nuno-moreira-e-tratado-como-negociavel-e-deve-deixar-o-vasco-um-ano-apos-gol-na-final-da-copa-do-brasil"], "exigir": ["nuno"]},
  "nu2": {"materia": ["https://www.netvasco.com.br/n/398591/vasco-esta-proximo-de-concluir-a-venda-de-nuno-moreira-para-o-santos-laguna"], "exigir": ["nuno"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "compartilhar", "fala": "Qual desses negócios é o melhor pro seu time? Responde nos comentários e manda pro amigo corneta."},
 "publicar": {
  "titulo": "Mercado da bola 27/12: Kanu, Lyncon e Nuno Moreira 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (27/12/2026): o São Paulo encaminhou a contratação do zagueiro Kanu, do Bahia, por duas temporadas (ainda não assinado); o Internacional encaminhou o empréstimo do zagueiro Lyncon, do Vasco, até o fim de 2027; e o Vasco negocia a venda do meia Nuno Moreira ao Santos Laguna, do México. Nenhum desses negócios tinha anúncio oficial até a gravação.\n\nQual desses negócios é o melhor pro seu time? Comenta 👇\n\nFontes: Lance!, Bahia Notícias, Imirante, A Tarde, Itatiaia, Netvasco (cita ESPN e ge), Record México, SpaceMoney (24 a 27/12/2026).\nFotos: Lance!, Imirante, A Tarde, Itatiaia e Netvasco (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #saopaulo #internacional #vasco #shorts",
  "tags": ["mercado da bola", "kanu", "lyncon", "nuno moreira", "resenha fc"],
  "comentario": "Qual negócio é o melhor pro seu time? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc106"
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
