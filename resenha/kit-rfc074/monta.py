#!/usr/bin/env python3
"""Short rfc074 — Ganso deixa o Fluminense (11/12/2026).
Fontes (11/12/2026; duas ou mais concordam):
  - Saída confirmada em 11/12, 37 anos, oito temporadas, contrato até 31/12: Placar, CartaCapital/Terra, Diário do Pará, Jornal Opinião.
  - 341 jogos e 30 gols: Placar, Diário do Pará, Jornal Opinião (comunicado do clube). CartaCapital cita 340 no corpo; usado o número do comunicado.
  - Libertadores 2023, Recopa 2024, Cariocas 2022 e 2023: Placar, CartaCapital, Diário do Pará.
  - Sem acordo de renovação: CartaCapital, Terra, Jornal Opinião. "Obrigado, Maestro!": comunicado (Placar, CartaCapital, Jornal Opinião).
  - Santos como possível destino (conversas/especulação, sem acerto): CartaCapital, Placar, Diário do Pará, O Liberal, Flashscore.
  - Fotos: CartaCapital, ABC do ABC, Diário do Pará, Jornal Opinião, O Liberal, Flashscore.
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "motor3"))
import kit # noqa: E402

CFG = json.loads(r'''{
 "linhas": [
  "Ganso está fora do Fluminense, depois de oito temporadas!",
  "Foram trezentos e quarenta e um jogos e trinta gols com a camisa tricolor.",
  "Ele levantou a Libertadores de dois mil e vinte e três, a Recopa e dois Cariocas.",
  "Sem acordo pra renovar, o clube se despediu assim: obrigado, Maestro!",
  "Aos trinta e sete anos, ele fica livre. E o Santos de Neymar pode ser o destino."
 ],
 "escudos": [
  "flu",
  "san"
 ],
 "escudos_wiki": {
  "san": "Santos FC"
 },
 "quando": "2026-12-12T19:30:00-03:00",
 "retratos": {
  "olhar": {
   "materia": [
    "https://www.cartacapital.com.br/esporte/fluminense-e-ganso-definem-futuro-do-jogador-saiba-o-desfecho/"
   ],
   "exigir": [
    "ganso"
   ]
  },
  "bola": {
   "materia": [
    "https://abcdoabc.com.br/ganso-e-alvo-do-santos-para-2027/",
    "https://placar.com.br/placar/fluminense-confirma-saida-de-ganso-especulado-no-santos/"
   ],
   "exigir": [
    "ganso"
   ]
  },
  "taca": {
   "materia": [
    "https://diariodopara.com.br/bola/fim-de-uma-era-ganso-deixa-o-fluminense-apos-oito-temporadas/"
   ],
   "exigir": [
    "ganso"
   ]
  },
  "maestro": {
   "materia": [
    "https://jornalopiniao.net/fluminense-anuncia-saida-de-ganso"
   ],
   "exigir": [
    "ganso"
   ]
  },
  "dupla": {
   "materia": [
    "https://www.oliberal.com/esportes/neymar-convida-ganso-para-jogar-no-santos-em-2027-1.1201544"
   ],
   "exigir": [
    "neymar"
   ]
  },
  "antiga": {
   "materia": [
    "https://www.flashscore.com.br/noticias/neymar-abre-as-portas-para-volta-de-ganso-ao-santos-so-falar-com-o-ceo/69yrpEtH/"
   ],
   "exigir": [
    "neymar"
   ]
  }
 },
 "cta": {
  "tipo": "compartilhar",
  "fala": "Ganso no Santos dá certo? Comenta e manda pro amigo santista."
 },
 "publicar": {
  "titulo": "Ganso deixa o Flu após 341 jogos. E agora, Santos? 😳 #fluminense",
  "descricao": "O Fluminense confirmou em 11/12 a saída de Paulo Henrique Ganso, 37 anos, depois de oito temporadas: 341 jogos, 30 gols, a Libertadores de 2023, a Recopa de 2024 e os Cariocas de 2022 e 2023. Não houve acordo para renovar, e o contrato vai até o fim de dezembro. O Santos, de Neymar, é apontado como possível destino; não há anúncio de acerto.\n\nGanso no Santos dá certo? Comenta 👇\n\nFontes: Placar, CartaCapital, Terra, Diário do Pará, Jornal Opinião (11/12/2026), O Liberal e Flashscore.\nFotos: CartaCapital, ABC do ABC, Diário do Pará, Jornal Opinião, O Liberal e Flashscore (uso editorial; imagens ilustrativas).\nRoteiro e narração com apoio de IA; gráficos gerados por código; escudos para fins informativos.",
  "tags": [
   "ganso",
   "fluminense",
   "santos",
   "neymar",
   "mercado da bola",
   "resenha fc"
  ],
  "comentario": "Ganso no Santos com Neymar: dá certo? 👇"
 },
 "id": "rfc074",
 "clipes": {},
 "grade": "neutro",
 "corte": 2.3,
 "efeitos": [
  [
   0,
   0.02,
   "vineboom",
   0.5
  ],
  [
   0,
   0.4,
   "pop",
   0.5
  ],
  [
   0,
   1.2,
   "impacto",
   0.6
  ],
  [
   1,
   0.06,
   "pop",
   0.45
  ],
  [
   1,
   0.7,
   "impacto",
   0.55
  ],
  [
   2,
   0.06,
   "pop",
   0.45
  ],
  [
   2,
   0.7,
   "ding",
   0.55
  ],
  [
   3,
   0.06,
   "pop",
   0.45
  ],
  [
   3,
   0.7,
   "impacto",
   0.55
  ],
  [
   4,
   0.06,
   "pop",
   0.45
  ],
  [
   4,
   0.7,
   "ding",
   0.55
  ]
 ]
}''')

_pacote = kit.pacote
def pacote(cfg):
    _pacote(cfg)
    f = kit.W / "resenha" / "publicar" / (cfg["id"] + ".json")
    j = json.loads(f.read_text(encoding="utf-8")); j["descricao"] = cfg["publicar"]["descricao"]
    f.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
kit.pacote = pacote

if __name__ == "__main__":
    kit.rodar(CFG, AQUI, sys.argv[1])
