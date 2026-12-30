#!/usr/bin/env python3
"""Short rfc112 — Giro do mercado da bola 30/12/2026 (Adson/São Paulo, André/Napoli, Klauss/Grêmio). Edição tv, trilha tensa.
Fontes (lidas em 30/12/2026, madrugada; todas 2026):
  - Adson (Vasco → São Paulo), empréstimo até o fim de 2027 com opção de compra, acordo NÃO oficial (documentos a assinar): NetVasco 27/12 13h11 (https://www.netvasco.com.br/n/398983/vasco-acerta-emprestimo-de-adson-ao-sao-paulo, Venê Casagrande/ESPN); Gazeta Esportiva 28/12 16h01 (https://www.gazetaesportiva.com/times/sao-paulo/sao-paulo-encaminha-contratacao-adson-vasco/); Lance 28/12 18h00 (https://www.lance.com.br/sao-paulo/sao-paulo-chega-a-acordo-com-vasco-por-adson-veja-detalhes.html); Itatiaia 27/12 15h06 (https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-paulista/sao-paulo-fc/sao-paulo-encaminha-contratacao-de-adson-atacante-do-vasco/, "encaminha"). Observação ao revisor: opção de compra 2 a 3 mi (ESPN) ou 2,5 mi € (demais); salário dividido (Itatiaia diz Vasco 70%); fim do contrato com o Vasco 2027 x 2028. A fala NÃO usa valores, só "acordo", "segundo a ESPN" e "não é oficial".
  - André (Corinthians → Napoli), venda encaminhada por cerca de 11 mi €, assinatura pendente, NÃO oficial: Gazeta Esportiva 28/12 15h18 (https://www.gazetaesportiva.com/times/corinthians/corinthians-acerta-venda-andre-napoli-66-milhoes/); Goal 28/12 (https://www.goal.com/br/not%C3%ADcias/corinthians-encaminha-venda-andre-napoli-11-milhoes-euros/bltc78c614da9b469d9); Lance 08/12 (https://www.lance.com.br/corinthians/corinthians-encaminha-venda-de-andre-para-o-napoli.html, primeira notícia, ESPN; usada também como foto). Observação ao revisor: o Flashscore/UOL (sem data legível) fala em 15 mi fixos + 5 de bônus, fase anterior; Gazeta e Goal concordam em 11 mi; a fala diz "cerca de" e "encaminha".
  - João Klauss (Los Angeles Galaxy → Grêmio), OFICIAL desde 28/12, contrato até o fim de 2028: Gazeta Esportiva 28/12 11h57 (https://www.gazetaesportiva.com/times/gremio/gremio-anuncia-retorno-de-joao-klauss-para-2027/); Jornal do Comércio 28/12 18h45 (https://www.jornaldocomercio.com/esportes/2026/12/1275547-gremio-anuncia-joao-klauss-ate-2028-e-se-despede-de-wagner-leonardo.html); Lance 28/12 11h11 (https://www.lance.com.br/gremio/gremio-anuncia-contratacao-de-joao-klauss-para-reforcar-o-ataque.html); O Povo 28/12 (https://www.opovo.com.br/esportes/futebol/2026/12/28/gremio-anuncia-a-contratacao-do-atacante-joao-klauss-para-2027.html).
  - NÃO usados: Danilo/Palmeiras (matérias de 16 a 22/12, sem fato novo), Gabigol (já no rfc110), valores em reais, salários.
  - Fotos extras: Metrópoles, Itatiaia (Klauss), Flashscore (André 28/12, UOL), NetVasco (Adson). Fotos: só das matérias acima (trava exigir pelo nome); conferir rosto na conferência.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem fecha negócio hoje no mercado da bola? São Paulo, Corinthians e Grêmio estão nas notícias.",
 "O São Paulo chegou a um acordo com o Vasco pelo atacante Adson: empréstimo até o fim de dois mil e vinte e sete, segundo a ESPN. Ainda não é oficial.",
 "O Corinthians encaminha a venda do meio-campista André ao Napoli, por cerca de onze milhões de euros, segundo a Gazeta Esportiva. Falta assinar.",
 "E já é oficial: o Grêmio anunciou o atacante João Klauss, ex-Los Angeles Galaxy, com contrato até o fim de dois mil e vinte e oito."
]
CFG = {
 "escudos": ["sao", "cor", "gre", "vas"],
 "escudos_wiki": {"nap": "Società Sportiva Calcio Napoli", "lag": "Los Angeles Galaxy"},
 "quando": "2026-12-30T10:30:00-03:00",
 "retratos": {
  "ad1": {"materia": ["https://www.lance.com.br/sao-paulo/sao-paulo-chega-a-acordo-com-vasco-por-adson-veja-detalhes.html"], "exigir": ["adson"]},
  "ad2": {"materia": ["https://www.netvasco.com.br/n/398983/vasco-acerta-emprestimo-de-adson-ao-sao-paulo"], "exigir": ["adson"]},
  "an1": {"materia": ["https://www.lance.com.br/corinthians/corinthians-encaminha-venda-de-andre-para-o-napoli.html"], "exigir": ["andré", "andre"]},
  "an2": {"materia": ["https://www.flashscore.com.br/noticias/corinthians-ajusta-detalhes-e-encaminha-venda-de-andre-ao-napoli/2ZHRk5M0/"], "exigir": ["andré", "andre"]},
  "kl1": {"materia": ["https://www.metropoles.com/esportes/gremio-anuncia-joao-klauss-veja-lances-do-atacante-no-la-galaxy-da-mls", "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/gremio/gremio-anuncia-a-contratacao-do-atacante-joao-klauss/"], "exigir": ["klauss"]},
  "kl2": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-do-sul/gremio/substituto-de-carlos-vinicius-gremio-fecha-com-reforco-e-reabre-disputa-no-ataque/", "https://www.bnews.com.br/noticias/esporte/de-volta-ao-brasil-gremio-acerta-retorno-de-artilheiro-prata-da-casa-que-atuou-na-europa.html"], "exigir": ["klauss"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "pergunta", "fala": "O Adson vai dar certo no São Paulo? Responde sim ou não nos comentários."},
 "publicar": {
  "titulo": "Mercado da bola 30/12: Adson, André e Klauss 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (30/12/2026): São Paulo e Vasco chegaram a acordo pelo empréstimo de Adson até o fim de 2027, segundo a ESPN (ainda não oficial); o Corinthians encaminha a venda de André ao Napoli por cerca de 11 milhões de euros, segundo a Gazeta Esportiva e o Goal (falta assinar); e o Grêmio anunciou oficialmente o atacante João Klauss, ex-Los Angeles Galaxy, até o fim de 2028.\n\nO Adson vai dar certo no São Paulo? Responde sim ou não 👇\n\nFontes: NetVasco, Gazeta Esportiva, Lance!, Itatiaia, Goal, Jornal do Comércio e O Povo (27 e 28/12/2026).\nFotos: Lance!, Itatiaia, NetVasco, Gazeta Esportiva, Jornal do Comércio e O Povo (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #saopaulo #corinthians #gremio #shorts",
  "tags": ["mercado da bola", "adson", "andré corinthians", "joão klauss", "resenha fc"],
  "comentario": "O Adson vai dar certo no São Paulo? Sim ou não 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc112"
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
