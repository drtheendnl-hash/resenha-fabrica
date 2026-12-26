#!/usr/bin/env python3
"""Short rfc104 — Giro do mercado da bola 26/12/2026 (Gabigol/Santos x Cruzeiro, Mosquera/Vasco, Carlos Vinícius/Vasco, Peralta/Botafogo). Edição neon, trilha épica.
Fontes (conferidas em 26/12/2026, madrugada; todas 2026):
  - Gabigol (Cruzeiro dono do passe, Santos): sem acordo; Cruzeiro exige compensação; reapresentação no Cruzeiro em 2/1 se nada mudar. CNN Brasil 22/12 (https://www.cnnbrasil.com.br/esportes/futebol/santos/santos-resiste-a-comprar-gabigol-e-cruzeiro-define-posicao-antes-de-reuniao/, cita Central da Toca e Itatiaia); Band 23/12, Héverton Guimarães (https://www.band.com.br/esportes/futebol/times/santos/cruzeiro-rejeita-novo-emprestimo-de-gabigol-ao-santos-e-faz-exigencia); ABC do ABC 22/12 (https://abcdoabc.com.br/gabigol-no-santos-em-2027-entenda-como-estao-a/). Observação ao revisor: Band diz que o Cruzeiro não topa novo empréstimo; CNN diz que o Santos prioriza renovar o empréstimo. A fala só usa o que as três concordam (sem acordo, Cruzeiro pede compensação, 2 de janeiro).
  - Henry Mosquera (Bragantino → Vasco), quatro temporadas: Lance 16/12, Venê Casagrande (https://www.lance.com.br/vasco/vasco-acerta-contratacao-de-henry-mosquera-do-bragantino.html); CNN Brasil 22/12, Itatiaia (https://www.cnnbrasil.com.br/esportes/futebol/vasco-da-gama/vasco-finaliza-tramites-e-assina-com-mosquera-por-quatro-temporadas/); Netvasco 17/12 (ge, "encaminhou"). Sem anúncio oficial lido: a fala diz "acertou" e que ainda não há anúncio oficial. Valores divergem (4,5 mi de euros x R$ 27 a 28 mi): nenhum valor na fala.
  - Carlos Vinícius (Grêmio → Vasco), pré-contrato de dois anos: ge via Lance 19/11 (https://www.lance.com.br/vasco/vasco-tem-pre-contrato-com-carlos-vinicius-para-2027.html), Flashscore (https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-destaque-do-gremio-carlos-vinicius-assina-pre-contrato-com-o-vasco/tKmda4eo/), Netvasco 19/11, Brasileirão.com.br 25/12 (reafirma "segundo o ge, assinou pré-contrato"). Sem anúncio oficial.
  - Mateo Peralta (Danubio-URU → Botafogo), quatro temporadas: Tupi 24/12, Ramiro Soria/Carve Deportiva (https://www.tupi.fm/esportes/mateo-peralta-no-botafogo-reforco-2027/); Revista Oeste 21 a 25/12 (cita ge; https://revistaoeste.com/esporte/mercado-da-bola-do-botafogo-2027-contratacoes-quem-chega-e-quem-sai/); Boca (out, superada). Observação: as duas divergem se o Danubio já liberou o jogador: a fala diz só "perto de assinar".
  - NÃO usados: valores, salários, datas de exame.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "O mercado da bola não para! O Gabigol fica no Santos ou volta pro Cruzeiro? E o Vasco foi atrás de mais reforços.",
 "Santos e Cruzeiro seguem sem acordo por Gabigol. O Cruzeiro pede compensação e, sem acerto, o atacante se reapresenta lá no dia dois de janeiro.",
 "No Vasco, Henry Mosquera, do Bragantino, acertou por quatro temporadas, segundo o Lance e a CNN. Ainda sem anúncio oficial.",
 "E Carlos Vinícius, do Grêmio, assinou pré-contrato de dois anos com o Vasco, segundo o ge.",
 "No Botafogo, o uruguaio Mateo Peralta, do Danubio, está perto de assinar por quatro temporadas."
]
CFG = {
 "escudos": ["vas", "bot", "rbb", "gre"],
 "escudos_wiki": {"san": "Santos Futebol Clube", "cru": "Cruzeiro Esporte Clube", "dan": "Club Atlético Danubio"},
 "quando": "2026-12-26T10:30:00-03:00",
 "retratos": {
  "gb1": {"materia": ["https://www.cnnbrasil.com.br/esportes/futebol/santos/santos-resiste-a-comprar-gabigol-e-cruzeiro-define-posicao-antes-de-reuniao/"], "exigir": ["gabigol"]},
  "gb2": {"materia": ["https://abcdoabc.com.br/gabigol-no-santos-em-2027-entenda-como-estao-a/", "https://tribunadejundiai.com.br/noticias/gabigol-fica-no-santos-negociacao-esfria/"], "exigir": ["gabigol"]},
  "mo1": {"materia": ["https://www.cnnbrasil.com.br/esportes/futebol/vasco-da-gama/vasco-finaliza-tramites-e-assina-com-mosquera-por-quatro-temporadas/"], "exigir": ["mosquera"]},
  "mo2": {"materia": ["https://www.lance.com.br/vasco/vasco-acerta-contratacao-de-henry-mosquera-do-bragantino.html"], "exigir": ["mosquera"]},
  "cv1": {"materia": ["https://www.flashscore.com.br/noticias/futebol-brasileirao-serie-a-destaque-do-gremio-carlos-vinicius-assina-pre-contrato-com-o-vasco/tKmda4eo/"], "exigir": ["vinícius", "vinicius"]},
  "cv2": {"materia": ["https://www.lance.com.br/vasco/vasco-tem-pre-contrato-com-carlos-vinicius-para-2027.html"], "exigir": ["vinícius", "vinicius"]},
  "pe1": {"materia": ["https://www.tupi.fm/esportes/mateo-peralta-no-botafogo-reforco-2027/"], "exigir": ["peralta"]},
  "pe2": {"materia": ["https://boca.com.br/esportes/botafogo-negocia-mateo-peralta"], "exigir": ["peralta"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "seguir", "fala": "Qual desses negócios te surpreendeu? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Mercado da bola 26/12: Gabigol, Vasco e Botafogo 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (26/12/2026): Santos e Cruzeiro seguem sem acordo por Gabigol (o Cruzeiro pede compensação; sem acerto, ele se reapresenta em 2 de janeiro); o Vasco acertou a vinda de Henry Mosquera, do Bragantino, por quatro temporadas; Carlos Vinícius, do Grêmio, assinou pré-contrato de dois anos com o Vasco (segundo o ge); e o Botafogo está perto de assinar com o uruguaio Mateo Peralta, do Danubio. Nenhum desses negócios tinha anúncio oficial até a gravação.\n\nQual negócio te surpreendeu? Comenta 👇\n\nFontes: CNN Brasil (cita Itatiaia), Band (Jogo Aberto), ABC do ABC, Tribuna de Jundiaí, Lance!, Netvasco, Flashscore (ge), Brasileirão.com.br, Tupi (cita Carve Deportiva), Revista Oeste (21 a 25/12/2026).\nFotos: CNN Brasil, ABC do ABC, Lance!, Flashscore, Tupi e Boca (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #gabigol #vasco #botafogo #shorts",
  "tags": ["mercado da bola", "gabigol", "vasco", "botafogo", "resenha fc"],
  "comentario": "Qual negócio te surpreendeu? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [4, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc104"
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
