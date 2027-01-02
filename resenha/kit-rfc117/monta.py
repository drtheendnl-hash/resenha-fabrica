#!/usr/bin/env python3
"""Short rfc117 — Giro do mercado da bola 02/01/2027 (Veiga/Palmeiras, Adson/São Paulo x Vasco, Júnior Santos/Juventude). Edição jornal, trilha tensa.
Fontes (lidas em 02/01/2027, madrugada; todas 2026/2027):
  - Raphael Veiga (meia, 31 anos) de volta ao Palmeiras após o empréstimo ao América-MEX: Lance 01/01/2027 ("Raphael Veiga está de volta ao Palmeiras", https://www.lance.com.br/futebol-nacional/mercado-da-bola-saiba-as-principais-movimentacoes-desta-sexta-feira-01-01.html); Abel Ferreira confirmou em 11/12/2026: Tribuna de Jundiaí (https://tribunadejundiai.com.br/mais/esportes/raphael-veiga-retorna-ao-palmeiras-em-2027-confirma-abel/) e Lance (https://www.lance.com.br/fora-de-campo/torcida-do-palmeiras-reage-a-volta-de-veiga-nunca.html). Valores divergem (R$ 33 mi x R$ 34 mi da compra): a fala NÃO usa valores.
  - Adson (atacante, Vasco): negociação com o São Paulo CANCELADA em 01/01/2027: Lance 01/01 (mesma página do mercado) e Revista Oeste 01/01 15h56 (https://revistaoeste.com/esporte/sao-paulo-desiste-contratacao-atacante-vasco/, cita UOL). Motivo (ressalva nos exames) só na Oeste/UOL: NÃO entra na fala.
  - Júnior Santos (atacante, Atlético-MG → Juventude, empréstimo até dez/2027), SEM anúncio oficial: Lance 30/12/2026 (https://www.lance.com.br/atletico-mineiro/atletico-mg-encaminha-emprestimo-de-junior-santos-a-clube-da-serie-a.html, "expectativa"); NC News 30/12/2026 (https://ncnews.com.br/2026/12/30/atletico-empresta-junior-santos-juventude-recebe-duas-joias/, "fechou", fontes anônimas). Fontes discordam no grau de certeza: a fala usa "encaminha". Valores/salário NÃO entram.
  - NÃO usados: Mandaca/Grêmio (oficial só no Lance 01/01; demais fontes de novembro), Soteldo (sem fonte de anúncio), Richarlison (já noticiado em dezembro).
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Quem volta e quem desiste no mercado da bola? Três notícias para você não ficar de fora.",
 "O Palmeiras tem de volta o meia Raphael Veiga, de trinta e um anos, que terminou o empréstimo ao América, do México, segundo o Lance e a Tribuna de Jundiaí.",
 "O São Paulo desistiu do atacante Adson, do Vasco. A negociação foi cancelada na sexta, segundo o Lance e a Revista Oeste.",
 "E o Atlético Mineiro encaminha o empréstimo do atacante Júnior Santos ao Juventude, segundo o Lance e a NC News. Ainda não há anúncio oficial."
]
CFG = {
 "escudos": ["pal", "sao", "vas"],
 "escudos_wiki": {"ame": "Club América", "cam": "Clube Atlético Mineiro", "juv": "Esporte Clube Juventude"},
 "quando": "2027-01-02T10:30:00-03:00",
 "retratos": {
  "vg1": {"materia": ["https://www.lance.com.br/fora-de-campo/torcida-do-palmeiras-reage-a-volta-de-veiga-nunca.html"], "exigir": ["veiga"]},
  "vg2": {"materia": ["https://tribunadejundiai.com.br/mais/esportes/raphael-veiga-retorna-ao-palmeiras-em-2027-confirma-abel/"], "exigir": ["veiga"]},
  "vg3": {"materia": ["https://revistaoeste.com/esporte/raphael-veiga-volta-palmeiras-abel-ferreira-mundial/"], "exigir": ["veiga"]},
  "ad1": {"materia": ["https://revistaoeste.com/esporte/sao-paulo-desiste-contratacao-atacante-vasco/"], "exigir": ["adson"]},
  "ad2": {"materia": ["https://www.netvasco.com.br/n/398983/vasco-acerta-emprestimo-de-adson-ao-sao-paulo"], "exigir": ["adson"]},
  "js1": {"materia": ["https://www.lance.com.br/atletico-mineiro/atletico-mg-encaminha-emprestimo-de-junior-santos-a-clube-da-serie-a.html"], "exigir": ["júnior santos", "junior santos"]},
  "js2": {"materia": ["https://ncnews.com.br/2026/12/30/atletico-empresta-junior-santos-juventude-recebe-duas-joias/"], "exigir": ["júnior santos", "junior santos"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "4": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "pergunta", "fala": "Veiga volta a ser titular no Palmeiras? Comenta sim ou não."},
 "publicar": {
  "titulo": "Mercado da bola 02/01: Veiga, Adson e Júnior Santos 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (02/01/2027): o Palmeiras tem de volta o meia Raphael Veiga, que terminou o empréstimo ao América-MEX (segundo Lance e Tribuna de Jundiaí); o São Paulo desistiu do atacante Adson, do Vasco, e a negociação foi cancelada (segundo Lance e Revista Oeste); e o Atlético-MG encaminha o empréstimo do atacante Júnior Santos ao Juventude, ainda sem anúncio oficial (segundo Lance e NC News).\n\nVeiga volta a ser titular no Palmeiras? Comenta sim ou não 👇\n\nFontes: Lance!, Tribuna de Jundiaí, Revista Oeste e NC News (11/12/2026 a 01/01/2027).\nFotos: Lance!, Tribuna de Jundiaí, Revista Oeste, NetVasco e NC News, imagens ilustrativas, créditos nas matérias.\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #palmeiras #saopaulo #shorts",
  "tags": ["mercado da bola", "raphael veiga", "adson vasco", "júnior santos juventude", "resenha fc"],
  "comentario": "Veiga volta a ser titular no Palmeiras? Comenta sim ou não 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc117"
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
