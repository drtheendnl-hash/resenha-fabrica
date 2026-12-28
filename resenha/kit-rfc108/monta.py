#!/usr/bin/env python3
"""Short rfc108 — Giro do mercado da bola 28/12/2026 (Adson/São Paulo, Jair/Botafogo, Melk/Grêmio). Edição tv, trilha tensa.
Fontes (conferidas em 28/12/2026, madrugada; todas 2026):
  - Adson (Vasco → São Paulo), empréstimo até o fim de 2027, sem anúncio oficial: ESPN Brasil 27/12 (https://www.espn.com.br/futebol/sao-paulo/artigo/_/id/17680070/sao-paulo-chega-acordo-vasco-acerta-contratacao-adson-ex-corinthians, Felipe Silva; "perto de anunciar", "troca de documentos"); Netvasco 27/12 (https://netvasco.com.br/n/398983/vasco-acerta-emprestimo-de-adson-ao-sao-paulo, cita Venê Casagrande/SBT e ESPN); Bolavip 27/12 (https://br.bolavip.com/sao-paulo/sao-paulo-contratacao-adson); Terra/Jogada10 27/12 (https://www.terra.com.br/esportes/futebol/mercado-da-bola/sao-paulo-se-acerta-com-vasco-e-encaminha-a-contratacao-de-adson,e30cbb4cac6f0b2fdb57b8980bcf84fahvoc022o.html). Concordam: empréstimo de um ano / até o fim de 2027, sem oficial. Observação ao revisor: valor da opção de compra diverge (2 a 3 mi de euros na ESPN/Bolavip; 2,5 mi no Netvasco) e % do salário também; a fala NÃO usa valor nem salário.
  - Jair (Vasco → Botafogo), contrato de duas temporadas, sem anúncio oficial do clube: Netvasco 26/12 (https://www.netvasco.com.br/n/398955/botafogo-acerta-a-contratacao-de-jair-ex-vasco, fonte ge/Venê Casagrande); ESPN Brasil 26/12 (https://www.espn.com.br/futebol/mercado-da-bola/artigo/_/id/17678426/botafogo-acerta-contratacao-jair-vasco); Terra/Jogada10 26/12 (https://www.terra.com.br/esportes/futebol/mercado-da-bola/botafogo-acerta-a-contratacao-de-jair-do-vasco,eae34a8d720fc765f507cde9cf5f69526jkbo6s6.html); Lance 27/12 (https://www.lance.com.br/fora-de-campo/rivais-se-surpreendem-com-reforcos-do-botafogo-para-a-serie-b.html). Os quatro concordam em "acertou" e duas temporadas. Observação ao revisor: quem deu primeiro varia (SBT, Venê Casagrande, ge); a fala atribui só à ESPN.
  - Melk (Ceará → Grêmio), negociação encaminhada, não oficial: Diário do Nordeste 24/12 (https://diariodonordeste.verdesmares.com.br/jogada/ceara-encaminha-venda-de-melk-ao-gremio-e-deve-manter-pelo-menos-20-dos-direitos-do-jogador-1.3814177, "acordo apalavrado, ainda não oficializado"); O Povo 24/12 (https://www.opovo.com.br/esportes/futebol/times/ceara/2026/12/24/melk-tem-negociacao-avancada-com-o-gremio-e-costura-acordo-com-o-ceara.html, Lucas Mota); Boca Notícias 25/12 (https://boca.com.br/esportes/gremio-avanca-na-contratacao-do-meia-atacante-melk). Não encontrei notícia mais nova (busca de 28/12). Observação ao revisor: o formato do negócio (venda x rescisão com compensação) varia entre as fontes; a fala diz só "encaminha" e "ainda não é oficial".
  - NÃO usados: valores, salários, Lucas Rodrigues (Goiás→Vasco, ainda sem acordo e já bem coberto), Jair Cunha (outro jogador, de 2025).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem mexeu no mercado da bola nos últimos dias? São Paulo, Botafogo e Grêmio estão no centro das notícias.",
 "O São Paulo encaminhou o empréstimo do ponta Adson, do Vasco, até o fim de dois mil e vinte e sete, segundo a ESPN. Ainda sem anúncio oficial.",
 "O Botafogo acertou a contratação do volante Jair, ex-Vasco, por duas temporadas, segundo a ESPN. O clube ainda não anunciou.",
 "E o Grêmio encaminha a contratação do meia Melk, do Ceará, segundo O Povo e o Diário do Nordeste. Ainda não é oficial."
]
CFG = {
 "escudos": ["sao", "vas", "bot", "gre"],
 "escudos_wiki": {"cea": "Ceará Sporting Club"},
 "quando": "2026-12-28T10:30:00-03:00",
 "retratos": {
  "ad1": {"materia": ["https://www.terra.com.br/esportes/futebol/mercado-da-bola/sao-paulo-se-acerta-com-vasco-e-encaminha-a-contratacao-de-adson,e30cbb4cac6f0b2fdb57b8980bcf84fahvoc022o.html"], "exigir": ["adson"]},
  "ad2": {"materia": ["https://br.bolavip.com/sao-paulo/sao-paulo-contratacao-adson", "https://netvasco.com.br/n/398983/vasco-acerta-emprestimo-de-adson-ao-sao-paulo"], "exigir": ["adson"]},
  "ja1": {"materia": ["https://www.netvasco.com.br/n/398955/botafogo-acerta-a-contratacao-de-jair-ex-vasco"], "exigir": ["jair"]},
  "ja2": {"materia": ["https://www.terra.com.br/esportes/futebol/mercado-da-bola/botafogo-acerta-a-contratacao-de-jair-do-vasco,eae34a8d720fc765f507cde9cf5f69526jkbo6s6.html", "https://www.espn.com.br/futebol/mercado-da-bola/artigo/_/id/17678426/botafogo-acerta-contratacao-jair-vasco"], "exigir": ["jair"]},
  "me1": {"materia": ["https://diariodonordeste.verdesmares.com.br/jogada/ceara-encaminha-venda-de-melk-ao-gremio-e-deve-manter-pelo-menos-20-dos-direitos-do-jogador-1.3814177"], "exigir": ["melk"]},
  "me2": {"materia": ["https://www.opovo.com.br/esportes/futebol/times/ceara/2026/12/24/melk-tem-negociacao-avancada-com-o-gremio-e-costura-acordo-com-o-ceara.html", "https://boca.com.br/esportes/gremio-avanca-na-contratacao-do-meia-atacante-melk"], "exigir": ["melk"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "curtir", "fala": "Qual dessas contratações assusta mais o seu time? Deixa o like e responde nos comentários."},
 "publicar": {
  "titulo": "Mercado da bola 28/12: Adson, Jair e Melk 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (28/12/2026): o São Paulo encaminhou o empréstimo do ponta Adson, do Vasco, até o fim de 2027; o Botafogo acertou a contratação do volante Jair, ex-Vasco, por duas temporadas; e o Grêmio encaminha a contratação do meia Melk, do Ceará. Nenhum desses negócios tinha anúncio oficial até a gravação.\n\nQual dessas contratações assusta mais o seu time? Comenta 👇\n\nFontes: ESPN Brasil, Netvasco, Bolavip, Terra (Jogada10), Lance!, Diário do Nordeste, O Povo e Boca Notícias (24 a 27/12/2026).\nFotos: Terra/Jogada10, Bolavip, Netvasco, Terra, Diário do Nordeste e O Povo (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #saopaulo #botafogo #gremio #shorts",
  "tags": ["mercado da bola", "adson", "jair", "melk", "resenha fc"],
  "comentario": "Qual contratação assusta mais o seu time? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc108"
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
