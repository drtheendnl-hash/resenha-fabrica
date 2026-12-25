#!/usr/bin/env python3
"""Short rfc102 — Giro do mercado da bola 25/12/2026 (Lucas Barbosa/Palmeiras, Jajá/Grêmio, Dadá Belmonte/Inter). Edição jornal, trilha épica.
Fontes (conferidas em 25/12/2026, madrugada; todas 2026):
  - Lucas Barbosa (Bragantino) → Palmeiras, com Erick Belé indo ao Bragantino: 365Scores 24/12 17h16 (cita ESPN: "acertam", exames na segunda 28/12; https://www.365scores.com/pt-br/news/magazine/palmeiras-bragantino-acertam-troca-erick-bele-lucas-barbosa/); CNN Brasil 21/12 (cita Itatiaia; https://www.cnnbrasil.com.br/esportes/futebol/palmeiras/lucas-barbosa-treina-em-separado-no-bragantino-negociacao-avanca-com-palmeiras/); Mixvale 21/12 (https://www.mixvale.com.br/2026/12/21/palmeiras-acerta-compra-de-lucas-barbosa-e-cede-erick-bele/); Tribuna de Jundiaí 22/12. Observação ao revisor: valores divergem (Mixvale R$ 45 mi por 80% dos direitos; CNN/Tribuna 7 mi de euros + Belé; 365Scores "não divulgados") e a data dos exames também: NENHUM valor nem data de exame na fala. Uso "acertou" (ESPN) e "faltam exames e assinatura".
  - Jajá (Remo) → Grêmio, empréstimo de uma temporada com opção de compra: 365Scores 24/12 14h47 (Venê Casagrande: acerto, faltam exames; https://www.365scores.com/pt-br/news/magazine/gremio-acerta-contratacao-atacante-jaja-remo/); Bolavip 24/12 10h30 (Venê; https://br.bolavip.com/mercado-da-bola/gremio-acerta-contratacao-jaja-emprestimo); DOL 24/12 (Jorge Nicola, Bandsports: perto, só falta assinar; https://dol.com.br/esporte/remo/971774/queda-do-remo-ativa-clausula-e-jaja-fica-perto-do-gremio); Remo 100% 24/12 (Nicola; confirmado por Zero Hora e O Liberal); Zona Mista 24/12 17h52 ("perto de concluir"). Observação: veículos divergem entre "acertou" e "perto"; usei "acertou, segundo Venê Casagrande, faltam exame e assinatura".
  - Dadá Belmonte (CRB) → Inter, empréstimo de um ano com opção de compra: 1News/Correio Braziliense 23/12 (Lucas Collar, confirmado pelo ge; https://1news.correiobraziliense.com.br/noticia/916804/esportes/inter-esta-perto-de-fechar-com-atacante-conhecido-por-jair-ventura-23122026); TNH1 22/12 (https://www.tnh1.com.br/noticia/nid/crb-encaminha-emprestimo-de-dada-belmonte-ao-internacional/); 365Scores mercado hoje 24/12 ("encaminhado", Lucas Collar). Sem anúncio oficial: "está perto de fechar".
  - NÃO usados: valores, salários, duração de contratos, data de exames.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Palmeiras, Grêmio e Inter mexeram no mercado. Qual desses negócios chama mais atenção?",
 "O Palmeiras acertou com o Bragantino a vinda do atacante Lucas Barbosa, e Erick Belé vai no negócio. Faltam exames e assinatura.",
 "O Grêmio acertou o empréstimo de Jajá, do Remo, por uma temporada, segundo Venê Casagrande. Falta o exame e a assinatura.",
 "E o Inter está perto de fechar com Dadá Belmonte, do CRB, por empréstimo de um ano, com opção de compra."
]
CFG = {
 "escudos": ["pal", "gre", "int", "rbb"],
 "escudos_wiki": {"rem": "Clube do Remo", "crb": "Clube de Regatas Brasil"},
 "quando": "2026-12-25T10:30:00-03:00",
 "retratos": {
  "bb1": {"materia": ["https://www.cnnbrasil.com.br/esportes/futebol/palmeiras/lucas-barbosa-treina-em-separado-no-bragantino-negociacao-avanca-com-palmeiras/"], "exigir": ["barbosa"]},
  "bb2": {"materia": ["https://www.mixvale.com.br/2026/12/21/palmeiras-acerta-compra-de-lucas-barbosa-e-cede-erick-bele/"], "exigir": ["barbosa"]},
  "ja1": {"materia": ["https://www.remo100porcento.com/futebol-profissional/2026/gremio-rs-encaminha-emprestimo-de-jaja-sem-compensacao-financeira-ao-remo"], "exigir": ["jajá", "jaja"]},
  "ja2": {"materia": ["https://www.365scores.com/pt-br/news/magazine/gremio-acerta-contratacao-atacante-jaja-remo/"], "exigir": ["jajá", "jaja"]},
  "ja3": {"materia": ["https://br.bolavip.com/mercado-da-bola/gremio-acerta-contratacao-jaja-emprestimo"], "exigir": ["jajá", "jaja"]},
  "da1": {"materia": ["https://www.tnh1.com.br/noticia/nid/crb-encaminha-emprestimo-de-dada-belmonte-ao-internacional/"], "exigir": ["dadá", "dada", "belmonte"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "seguir", "fala": "Qual desses negócios te surpreendeu? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Mercado da bola 25/12: Palmeiras, Grêmio e Inter 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (25/12/2026): o Palmeiras acertou com o Bragantino a vinda de Lucas Barbosa, com Erick Belé no negócio (faltam exames e assinatura); o Grêmio acertou o empréstimo de Jajá, do Remo, por uma temporada (falta exame e assinatura); e o Inter está perto de fechar com Dadá Belmonte, do CRB, por empréstimo de um ano com opção de compra. Nenhum negócio tinha anúncio oficial até a gravação.\n\nQual negócio chama mais atenção? Comenta 👇\n\nFontes: 365Scores (cita ESPN e Venê Casagrande), CNN Brasil (cita Itatiaia), Mixvale, Bolavip, DOL, Remo 100% (cita Jorge Nicola), 1News/Correio Braziliense (cita Lucas Collar e ge), TNH1 (21 a 24/12/2026).\nFotos: CNN Brasil, Mixvale, Remo 100%, 365Scores, Bolavip e TNH1 (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #palmeiras #gremio #internacional #shorts",
  "tags": ["mercado da bola", "palmeiras", "gremio", "internacional", "resenha fc"],
  "comentario": "Qual negócio chama mais atenção? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc102"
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
