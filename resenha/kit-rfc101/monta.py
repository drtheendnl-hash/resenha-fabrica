#!/usr/bin/env python3
"""Short rfc101 — Giro do mercado da bola 24/12/2026 (Alexsander/Palmeiras, Jacy/Santos, Luiz Araújo/Grêmio). Edição tv, trilha tensa.
Fontes (conferidas em 24/12/2026, madrugada):
  - Alexsander (Atlético-MG), proposta do Palmeiras com dinheiro e dois jogadores (Emiliano Martínez e Felipe Anderson): Bolavip 23/12 (https://br.bolavip.com/mercado-da-bola/atletico-mg-recebe-proposta-do-palmeiras-pelo-volante-alexsander, cita Agência RTI Esporte); Terra 23/12 (https://www.terra.com.br/esportes/futebol/mercado-da-bola/palmeiras-oferece-dinheiro-e-dois-jogadores-ao-atletico-mg-por-alexsander,c4c9e8a85fcca65229df2536373ad83astvis7oy.html); Portal do Palestra (https://portaldopalestra.com.br/palmeiras-alexsander-atletico-mg-proposta-emiliano-martinez-felipe-anderson-volante-2027/); RTI Esporte (https://rtiesporte.com.br/palmeiras-jogadores-atletico-mg-alexsander/). Valor em euros só na RTI/Bolavip: NÃO usado.
  - Jacy (Coritiba), nova proposta do Santos, Coritiba avalia e tenta renovar: Bolavip 23/12 20h04 (https://br.bolavip.com/mercado-da-bola/santos-formaliza-proposta-por-jacy-coritiba-avalia-oferta, cita ge); UmDois Esportes 20/12 (https://www.umdoisesportes.com.br/coritiba/neymar-quer-santos-volta-atras-e-oferece-r-15-milhoes-ao-coritiba-pelo-zagueiro-jacy/, cita ge); Mixvale 21/12 (https://www.mixvale.com.br/2026/12/21/coritiba-recusa-oferta-do-santos-por-jacy-e-negocia-renovacao/). Valor (2,5 milhões de euros) varia de fonte e de real: NÃO usado. Observação ao revisor: o Bolavip fala em proposta "formal"; as demais só em oferta sinalizada; usamos "fez proposta" e "avalia".
  - Luiz Araújo (Flamengo), Grêmio abriu conversa e o Flamengo recuou, nada acertado: Terra "Grêmio hoje" 23/12 (https://terra.com.br/esportes/gremio/gremio-hoje-ate-10-saidas-situacao-de-luiz-araujo-interesse-em-everton-ribeiro-negociacao-por-joao-klauss-renovacao-de-amuzu-e-chegada-de-bruno-rodrigues,e9327010e8222ec5c79dc25918e563eezcy05dmy.html, cita Venê Casagrande); 365Scores mercado 23/12 (https://www.365scores.com/pt-br/news/magazine/transferencias-futebol-hoje/, "negociação não vai mais acontecer", Venê Casagrande); Mixvale 21/12 (https://www.mixvale.com.br/2026/12/21/gremio-negocia-luiz-araujo-mas-flamengo-exige-compensacao/).
  - Cena do Luiz Araújo sem foto (identidade da foto não confirmada): clipe de banco + escudos.
  - NÃO usados: valores, salários, duração de contratos.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

LINHAS = [
 "Palmeiras, Santos e Grêmio mexeram no mercado. Qual é o negócio mais difícil de fechar?",
 "O Palmeiras fez proposta ao Atlético-MG pelo volante Alexsander: dinheiro e dois jogadores, Emiliano Martínez e Felipe Anderson.",
 "O Santos voltou a atacar por Jacy, zagueiro do Coritiba. O Coritiba avalia a proposta e tenta renovar o contrato dele.",
 "Já o Grêmio queria Luiz Araújo, mas o Flamengo recuou, e o negócio não está acertado."
]
CFG = {
 "escudos": ["pal", "cam", "gre", "fla"],
 "escudos_wiki": {"cfc": "Coritiba Foot Ball Club", "san": "Santos Futebol Clube"},
 "quando": "2026-12-24T10:30:00-03:00",
 "retratos": {
  "al1": {"materia": ["https://br.bolavip.com/mercado-da-bola/atletico-mg-recebe-proposta-do-palmeiras-pelo-volante-alexsander"], "exigir": ["alexsander"]},
  "al2": {"materia": ["https://www.terra.com.br/esportes/futebol/mercado-da-bola/palmeiras-oferece-dinheiro-e-dois-jogadores-ao-atletico-mg-por-alexsander,c4c9e8a85fcca65229df2536373ad83astvis7oy.html", "https://rtiesporte.com.br/palmeiras-jogadores-atletico-mg-alexsander/"], "exigir": ["alexsander"]},
  "ja1": {"materia": ["https://www.umdoisesportes.com.br/coritiba/neymar-quer-santos-volta-atras-e-oferece-r-15-milhoes-ao-coritiba-pelo-zagueiro-jacy/"], "exigir": ["jacy"]},
  "ja2": {"materia": ["https://www.umdoisesportes.com.br/coritiba/santos-desiste-de-negociacao-com-jacy-zagueiro-do-coritiba/"], "exigir": ["jacy"]},
  "ja3": {"materia": ["https://www.mixvale.com.br/2026/12/21/coritiba-recusa-oferta-do-santos-por-jacy-e-negocia-renovacao/"], "exigir": ["jacy"]}
 },
 "clipes": {
  "0": {"buscas": [{"q": "soccer stadium night lights", "exigir": ["stadium", "football", "soccer"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:estadio"]},
  "3": {"buscas": [{"q": "soccer ball grass field", "exigir": ["soccer", "football", "ball"], "excluir": ["fans", "crowd", "flag", "people"]}], "reserva": ["mixkit:bola"]}
 },
 "cta": {"tipo": "seguir", "fala": "Qual desses negócios é o mais difícil de fechar? Comenta aí e segue o Resenha."},
 "publicar": {
  "titulo": "Mercado da bola 24/12: Palmeiras, Santos e Grêmio 🔁 #mercadodabola",
  "descricao": "Giro do mercado da bola (24/12/2026): o Palmeiras fez proposta ao Atlético-MG pelo volante Alexsander, com dinheiro e dois jogadores; o Santos voltou a atacar por Jacy, do Coritiba, que avalia e tenta renovar; e o Grêmio queria Luiz Araújo, mas o Flamengo recuou e nada está acertado.\n\nQual negócio é o mais difícil de fechar? Comenta 👇\n\nFontes: Bolavip, Terra, Portal do Palestra, RTI Esporte, UmDois Esportes, Mixvale e 365Scores (20 a 23/12/2026), que citam ge e Venê Casagrande.\nFotos: Bolavip, Terra, UmDois Esportes e Mixvale (imagens ilustrativas, créditos dos fotógrafos nas matérias).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos; clipes ilustrativos de banco.\n\n#mercadodabola #palmeiras #santos #gremio #shorts",
  "tags": ["mercado da bola", "palmeiras", "santos", "gremio", "resenha fc"],
  "comentario": "Qual negócio é o mais difícil de fechar? 👇"
 },
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [[0, 0.06, "pop", 0.45], [1, 0.06, "pop", 0.45], [2, 0.06, "pop", 0.45], [3, 0.06, "pop", 0.45], [0, 0.02, "impacto", 0.55]],
 "id": "rfc101"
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
