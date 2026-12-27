#!/usr/bin/env python3
"""Short rfc107 — "O nome de verdade desses craques (Parte 2)", série curiosa numerada (continuação do rfc099). Edição neon, trilha épica.
Fontes (conferidas em 27/12/2026):
  - Neymar = Neymar da Silva Santos Júnior: Kiddle (https://ninos.kiddle.co/Neymar, "Nombre completo Neymar da Silva Santos Júnior"), Store norske leksikon (https://snl.no/Neymar), Gran Enciclopèdia Catalana (https://www.enciclopedia.cat/gran-enciclopedia-catalana/neymar), Red Bull Atleta (https://www.redbull.com/in-en/athlete/neymar-da-silva-santos-junior). Observação: o site tunota.com escreve "Dos Santos"; as demais, "Santos": usei a forma da maioria.
  - Gabigol = Gabriel Barbosa Almeida: Wikipédia em inglês (https://en.wikipedia.org/wiki/Gabriel_Barbosa) e ESPN (https://www.espn.ph/football/player/_/id/195488/gabriel-barbosa-almeida). A Caras só traz "Gabriel Barbosa".
  - Vini Jr. = Vinícius José Paixão de Oliveira Júnior: IMDb (https://imdb.com/name/nm9942571/bio), eBiografia (https://www.ebiografia.com/vinicius_junior/), Wikiwand (https://wikiwand.com/simple/Vinícius_Júnior) e Real Madrid (ficha oficial, "Vinicius Paixao de Oliveira Junior").
  - Raphinha = Raphael Dias Belloli: FC Barcelona (https://www.fcbarcelona.com/en/football/first-team/players/24156/raphinha e https://players.fcbarcelona.com/en/player/2925-raphinha-raphael-dias-belloli) e Wikiwand (https://wikiwand.com/en/Raphinha).
  - Fotos: og:image de matérias recentes (Neymar: CNN Brasil e Lance 21/12; Gabigol: CNN Brasil e ABC do ABC 22/12; Vini Jr.: Lance, Folha PE e CNN Brasil, dez/2026; Raphinha: Flashscore, O Liberal e Folha PE) com trava de nome; se falhar, Wikimedia Commons.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Você sabe o nome de verdade destes craques? Parte dois.",
 "Neymar se chama Neymar da Silva Santos Júnior.",
 "Gabigol é Gabriel Barbosa Almeida.",
 "Vini Júnior é Vinícius José Paixão de Oliveira Júnior.",
 "E o Raphinha? Raphael Dias Belloli."
]
def R(*urls, exigir, q=None):
    d = {"materia": list(urls), "exigir": exigir}
    if q: d["q"] = q
    return d
CFG = {
 "escudos": [],
 "quando": "2026-12-27T18:30:00-03:00",
 "retratos": {
  "ne1": R("https://www.cnnbrasil.com.br/esportes/futebol/santos/neymar-renova-com-o-santos-ate-o-final-de-2027/", exigir=["neymar"], q="Neymar"),
  "ne2": R("https://www.lance.com.br/santos/santos-anuncia-renovacao-de-contrato-de-neymar.html", "https://www.metropoles.com/esportes/santos-anuncia-renovacao-de-contrato-com-neymar-ate-o-final-de-2027", exigir=["neymar"]),
  "ga1": R("https://www.cnnbrasil.com.br/esportes/futebol/santos/santos-resiste-a-comprar-gabigol-e-cruzeiro-define-posicao-antes-de-reuniao/", exigir=["gabigol"], q="Gabigol"),
  "ga2": R("https://abcdoabc.com.br/gabigol-no-santos-em-2027-entenda-como-estao-a/", "https://tribunadejundiai.com.br/noticias/gabigol-fica-no-santos-negociacao-esfria/", exigir=["gabigol"]),
  "vi1": R("https://www.lance.com.br/futebol-internacional/vini-jr-vive-ano-de-dr-com-o-real-madrid-entre-o-cansaco-e-a-lideranca-solitaria.html", exigir=["vini"], q="Vinícius Júnior"),
  "vi2": R("https://www.folhape.com.br/esportes/vini-jr-volta-ao-brasil-para-o-natal-e-da-o-tom-de-clima-tenso-no/530936/", "https://www.cnnbrasil.com.br/esportes/futebol/futebol-internacional/futebol-espanhol/vinicius-junior-comemora-semana-de-paz-no-brasil-apos-polemica-em-vitoria-do-real-madrid/", exigir=["vini"]),
  "ra1": R("https://www.flashscore.com.br/noticias/confira-os-numeros-incriveis-de-raphinha-na-atual-temporada/A9pHkADT/", exigir=["raphinha"], q="Raphinha"),
  "ra2": R("https://www.oliberal.com/esportes/raphinha-marca-2-gols-relampago-sobre-a-real-sociedad-na-ultima-vitoria-do-barcelona-em-2026-1.1206041", "https://www.folhape.com.br/esportes/raphinha-faz-hat-trick-e-barcelona-goleia-la-coruna-por-la-liga/526880/", exigir=["raphinha"]),
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer ball on grass close up", "exigir": ["ball", "soccer", "football"], "excluir": ["fans", "crowd", "flag", "people", "feet", "legs", "child", "kid", "boy", "girl"]}], "reserva": ["mixkit:bola"]},
  "3": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]}
 },
 "cta": {"tipo": "curtir", "fala": "Qual nome te surpreendeu mais? Comenta aí, que a parte três vem aí."},
 "publicar": {
  "titulo": "Nome de verdade dos craques (Parte 2): Neymar, Gabigol, Vini Jr. 🪪 #futebol",
  "descricao": "Parte 2: Neymar é Neymar da Silva Santos Júnior; Gabigol é Gabriel Barbosa Almeida; Vini Jr. é Vinícius José Paixão de Oliveira Júnior; Raphinha é Raphael Dias Belloli.\n\nQual nome te surpreendeu? Comenta 👇\n\nFontes: ficha oficial do Real Madrid e do FC Barcelona, Wikipédia, ESPN, IMDb, eBiografia, Store norske leksikon, Gran Enciclopèdia Catalana e Red Bull.\nFotos: CNN Brasil, Lance!, Metrópoles, ABC do ABC, Folha de Pernambuco, Flashscore e O Liberal (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; clipes ilustrativos de banco.\n\n#futebol #neymar #gabigol #vinijr #raphinha #shorts",
  "tags": ["futebol", "curiosidades", "nome verdadeiro", "neymar", "gabigol", "vini jr", "raphinha", "resenha fc"],
  "comentario": "Qual nome te surpreendeu? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [4, 0.06, "pop", 0.45]],
 "id": "rfc107"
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
