#!/usr/bin/env python3
"""Short rfc114 — Giro do mercado da bola 31/12/2026 (Gui Negão/Corinthians, Benedetti/Botafogo, Jair/Botafogo). Edição neon, trilha épica.
Fontes (lidas em 31/12/2026, madrugada; todas 2026):
  - Gui Negão (Corinthians → Erzurumspor, Turquia), NEGOCIAÇÃO de venda definitiva, NÃO oficial (informação do UOL): Lance 29/12 15h50 (https://www.lance.com.br/corinthians/atacante-pede-para-sair-e-corinthians-busca-venda-para-aliviar-caixa.html); Gazeta Esportiva 29/12 17h25 (https://www.gazetaesportiva.com/times/corinthians/corinthians-muda-negocio-e-pode-vender-gui-negao-a-clube-turco-veja-detalhes/). Observação ao revisor: valores divergem (Lance ~4 mi €; Gazeta US$ 4 mi ou 3 mi € na contraproposta; Band/ESPN 23/12 falavam em empréstimo com opção de 3,5 mi €); a fala NÃO usa valores nem idade.
  - Benedetti (Estudiantes → Botafogo), empréstimo acertado, NÃO oficial: Lance 28/12 10h54 (https://www.lance.com.br/botafogo/botafogo-vence-concorrencia-do-penarol-e-acerta-contratacao-de-gaston-benedetti-lateral-do-estudiantes.html, César Luis Merlo); Diário do Rio 29/12 16h44 (https://diariodorio.com/esporte/2026/12/29/botafogo-acerta-emprestimo-de-lateral-do-estudiantes-com-obrigacao-de-compra-em-caso-de-acesso-a-serie-a.html, ge); Itatiaia 28/12 (https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-carioca/botafogo/botafogo-encaminha-contratacao-de-jogador-que-foi-titular-na-decisao-da-libertadores/). Observação ao revisor: valores em euros (Lance) x dólares (Diário/ge) divergem; a fala NÃO usa valores.
  - Jair (Vasco → Botafogo), OFICIAL em 30/12, volante, contrato até dez/2028: Bolavip 30/12 18h23 (https://br.bolavip.com/botafogo/botafogo-anuncia-jair-primeiro-reforco-2027); Manchete Esportiva 30/12 19h00 (https://mancheteesportiva.com.br/mercado/botafogo-anuncia-jair-mateo-peralta-temporada-2027/5014/).
  - Fotos extras de matérias do mesmo assunto (Gui Negão): Band 23/12, ESPN 23/12, Itatiaia, Tribuna de Jundiaí; (Benedetti): Metrópoles.
  - NÃO usados: Wagner Leonardo/Bahia (oficial 28/12, mais de 48 h), Klauss/Adson/André (rfc112 de 30/12), Richarlison (24/12), Duda Sampaio (futebol feminino, 28/12).
  - Fotos: só das matérias acima e de matérias já citadas (trava exigir pelo nome); conferir rosto na conferência.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem está saindo e quem está chegando no mercado da bola? Corinthians e Botafogo estão nas notícias.",
 "O Corinthians negocia a venda do atacante Gui Negão ao Erzurumspor, da Turquia, segundo o Lance e a Gazeta Esportiva. Não é oficial.",
 "O Botafogo acertou o empréstimo do lateral argentino Benedetti, do Estudiantes, segundo o Lance e o Diário do Rio. Também não é oficial.",
 "E já é oficial: o Botafogo anunciou o volante Jair, ex-Vasco, com contrato até o fim de dois mil e vinte e oito."
]
CFG = {
 "escudos": ["cor", "bot", "vas"],
 "escudos_wiki": {"erz": "Erzurumspor FK", "est": "Estudiantes de La Plata"},
 "quando": "2026-12-31T10:30:00-03:00",
 "retratos": {
  "gn1": {"materia": ["https://www.band.com.br/esportes/futebol/times/corinthians/corinthians-recebe-proposta-de-time-da-turquia-por-gui-negao-veja-valores", "https://www.espn.com.br/futebol/corinthians/artigo?id=17671141"], "exigir": ["negão", "negao"]},
  "gn2": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/mercado-da-bola/por-que-internacional-nao-deve-avancar-por-gui-negao-do-corinthians/", "https://tribunadejundiai.com.br/mais/esportes/corinthians-recebe-nova-oferta-de-emprestimo-por-gui-negao/", "https://www.gazetaesportiva.com/times/corinthians/corinthians-proposta-clube-turco-gui-negao/"], "exigir": ["negão", "negao"]},
  "bn1": {"materia": ["https://www.lance.com.br/botafogo/botafogo-vence-concorrencia-do-penarol-e-acerta-contratacao-de-gaston-benedetti-lateral-do-estudiantes.html"], "exigir": ["benedetti"]},
  "bn2": {"materia": ["https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-carioca/botafogo/botafogo-encaminha-contratacao-de-jogador-que-foi-titular-na-decisao-da-libertadores/", "https://www.metropoles.com/esportes/botafogo-esta-proximo-de-acertar-a-contratacao-de-gaston-benedetti", "https://diariodorio.com/esporte/2026/12/29/botafogo-acerta-emprestimo-de-lateral-do-estudiantes-com-obrigacao-de-compra-em-caso-de-acesso-a-serie-a.html"], "exigir": ["benedetti"]},
  "jr1": {"materia": ["https://br.bolavip.com/botafogo/botafogo-anuncia-jair-primeiro-reforco-2027"], "exigir": ["jair"]},
  "jr2": {"materia": ["https://www.cnnbrasil.com.br/esportes/futebol/botafogo/botafogo-encaminha-contratacao-de-jair-do-vasco-e-multicampeao-pelo-atletico-mg/", "https://www.itatiaia.com.br/esportes/futebol/futebol-nacional/futebol-carioca/botafogo/botafogo-encaminha-a-contratacao-de-jair-ex-vasco-e-multicampeao-pelo-atletico/"], "exigir": ["jair"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "pergunta", "fala": "O Jair vai ajudar o Botafogo a subir? Responde sim ou não nos comentários."},
 "publicar": {
  "titulo": "Mercado da bola 31/12: Gui Negão, Benedetti e Jair 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (31/12/2026): o Corinthians negocia a venda do atacante Gui Negão ao Erzurumspor, da Turquia, segundo o Lance e a Gazeta Esportiva (não oficial); o Botafogo acertou o empréstimo do lateral argentino Benedetti, do Estudiantes, segundo o Lance e o Diário do Rio (não oficial); e o Botafogo anunciou oficialmente o volante Jair, ex-Vasco, com contrato até o fim de 2028.\n\nO Jair vai ajudar o Botafogo a subir? Responde sim ou não 👇\n\nFontes: Lance!, Gazeta Esportiva, Diário do Rio, Itatiaia, Bolavip e Manchete Esportiva (28 a 30/12/2026).\nFotos: Lance!, Gazeta Esportiva, Diário do Rio, Bolavip, CNN Brasil e Itatiaia (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #corinthians #botafogo #shorts",
  "tags": ["mercado da bola", "gui negão", "benedetti botafogo", "jair botafogo", "resenha fc"],
  "comentario": "O Jair vai ajudar o Botafogo a subir? Sim ou não 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc114"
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
