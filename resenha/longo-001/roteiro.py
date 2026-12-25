"""Vídeo longo 001 — Retrospectiva 2026 do futebol brasileiro (1920x1080).
Cada fala: (id, texto na tela, {opções}). Opções: diz = grafia para a voz; vel/tom = ajuste de ritmo e tom; pausa = silêncio depois (s).
Fatos conferidos em 25/12/2026, duas fontes cada; ver fontes.md."""

VEL = 12  # ritmo base da voz (%)
CAPS = [
 # id, meses acesos na régua, etiqueta, título do capítulo
 ("c0", None, "", ""),
 ("c1", [2, 2], "FEVEREIRO", "O favorito tropeça"),
 ("c2", [3, 3], "MARÇO", "8 a 0 e rua"),
 ("c3", [3, 10], "MARÇO A OUTUBRO", "A cadeira mais perigosa do Brasil"),
 ("c4", [5, 5], "MAIO", "O jogo que parecia o fim"),
 ("c5", [6, 7], "JUNHO E JULHO", "A Copa que doeu"),
 ("c6", [9, 11], "SETEMBRO A NOVEMBRO", "A virada"),
 ("c7", [11, 11], "28 DE NOVEMBRO", "O tetra"),
 ("c8", [12, 12], "2 DE DEZEMBRO", "A noite mais cruel do ano"),
 ("c9", [12, 12], "6 DE DEZEMBRO", "Três taças"),
 ("c10", [12, 12], "12 DE DEZEMBRO", "Faltou uma"),
 ("c11", [1, 12], "2026", "Quem foi o dono do ano?"),
]

# trilha por capítulo (gerada por código em ../motor-longo/som.py): estilo e tom
TRILHA = {"c0": ("tensao", 0), "c1": ("marcha", 0), "c2": ("tensao", 2), "c3": ("ginga", 0), "c4": ("marcha", 3), "c5": ("triste", 0), "c6": ("epica", 0), "c7": ("epica", 2), "c8": ("tensao", -2), "c9": ("marcha", 5), "c10": ("ginga", 2), "c11": ("epica", -2)}

F = {
"c0": [
 ("a1", "Um técnico ganhou de 8 a 0. E foi demitido naquela mesma madrugada.", dict(pausa=.35)),
 ("a2", "Uma final terminou com 23 jogadores expulsos.", dict(pausa=.3)),
 ("a3", "O campeão da América de 2024 caiu para a Série B.", dict(pausa=.3)),
 ("a4", "E um time abriu 7 pontos na liderança, viu o rival ser campeão dentro do seu estádio... e mesmo assim terminou o ano com 3 taças.", dict(pausa=.45)),
 ("a5", "Tudo isso em um ano só: 2026, no futebol brasileiro.", dict(pausa=.25)),
 ("a6", "E uma pergunta ficou no ar: quem foi o dono do ano, Palmeiras ou Flamengo? No final eu coloco os números dos dois lado a lado, e quem decide é você.", dict(pausa=.3)),
],
"c1": [
 ("b1", "Primeiro de fevereiro, Brasília. O Flamengo entra em campo como campeão do Brasil e campeão da América.", {}),
 ("b2", "Do outro lado, o Corinthians, valendo a Supercopa. Mais de 71 mil pessoas no estádio.", {}),
 ("b3", "E o favorito caiu. Gabriel Paulista fez o primeiro, e Yuri Alberto fechou nos acréscimos: 2 a 0, Corinthians campeão.", dict(vel=-3, pausa=.35)),
 ("b4", "O Flamengo ainda teve o Carrascal expulso. Guarda esse nome, porque ele volta nessa história.", dict(pausa=.35)),
 ("b5", "No mesmo mês, outra final: a Recopa, contra o Lanús. Derrota por 1 a 0 na Argentina. E no Maracanã, derrota de novo: 3 a 2, na prorrogação.", dict(vel=-3)),
 ("b6", "Acabou fevereiro, e o campeão da América já tinha deixado duas taças pelo caminho.", dict(pausa=.2)),
],
"c2": [
 ("d1", "Aí vem uma das cenas mais estranhas do ano.", {}),
 ("d2", "Semifinal do Carioca. Flamengo 8, Madureira 0. Oito a zero!", dict(vel=4, pausa=.3)),
 ("d3", "E mesmo assim, a torcida no estádio gritava: time sem vergonha.", dict(pausa=.3)),
 ("d4", "Poucas horas depois, de madrugada, o clube demitiu Filipe Luís. O mesmo técnico que, meses antes, tinha ganhado o Brasileirão e a Libertadores.", {}),
 ("d5", "Chegou Leonardo Jardim. E já no dia 8 de março veio taça: campeão carioca nos pênaltis, em cima do Fluminense, com o goleiro Rossi de herói.", {}),
 ("d6", "Naquele mesmo domingo, o Palmeiras foi campeão em São Paulo, e o Grêmio, no Rio Grande do Sul.", {}),
 ("d7", "Só que em Minas Gerais, a taça virou detalhe.", dict(tom=-2, pausa=.35)),
 ("d8", "Cruzeiro 1, Atlético 0, gol de Kaio Jorge. No fim do jogo, uma dividida com o goleiro Everson, e o clássico virou uma briga generalizada.", {}),
 ("d9", "A súmula do jogo: 12 expulsos do Cruzeiro... 11 do Atlético... 23 cartões vermelhos em um jogo só.", dict(vel=-4, pausa=.3)),
 ("d10", "Nunca tinha acontecido no futebol brasileiro. O recorde anterior era de 22.", dict(pausa=.2)),
],
"c3": [
 ("e1", "Agora, se você acha que 2026 foi difícil para os jogadores, é porque não olhou para os técnicos.", {}),
 ("e2", "Até o fim de outubro, 20 treinadores tinham sido demitidos na Série A. Dos 20 clubes, só 6 ainda estavam com o mesmo técnico.", dict(pausa=.35)),
 ("e3", "Um deles foi o Tite, no Cruzeiro: demitido uma semana depois de levantar a taça de campeão mineiro.", {}),
 ("e4", "O Cruzeiro chegou à oitava rodada em último lugar. Nenhuma vitória, 4 pontos.", {}),
 ("e5", "Foi aí que chegou o português Artur Jorge. Guarda essa imagem, Cruzeiro na lanterna, porque no fim do vídeo eu te mostro onde esse time foi parar.", {}),
 ("e6", "E guarda o Tite também. O ano dele ainda ia piorar.", dict(tom=-2, pausa=.25)),
],
"c4": [
 ("f1", "23 de maio, Maracanã. O líder Palmeiras visita o Flamengo.", {}),
 ("f2", "Lembra do Carrascal? Ainda no primeiro tempo, ele levanta o pé e acerta o Murilo. Cartão vermelho.", dict(pausa=.3)),
 ("f3", "Com um a mais, o Palmeiras passeou. Gols de Flaco López, Allan e Paulinho. 3 a 0, dentro do Maracanã.", dict(vel=-3, pausa=.3)),
 ("f4", "Olha a tabela: 38 pontos contra 31. Palmeiras 7 pontos na frente.", {}),
 ("f5", "Parecia campeonato encaminhado. Só que no meio do caminho tinha uma Copa do Mundo.", dict(pausa=.2)),
],
"c5": [
 ("g1", "A Copa da Seleção começou antes da bola rolar, na convocação. Carlo Ancelotti anunciou a lista, e nela tinha um nome que não jogava pela Seleção desde 2023: Neymar.", dict(vel=-3)),
 ("g2", "Na fase de grupos, 1 a 1 com Marrocos, 3 a 0 no Haiti e 3 a 0 na Escócia.", {}),
 ("g3", "No mata-mata, sufoco contra o Japão: virada por 2 a 1, com o gol da classificação nos acréscimos.", dict(pausa=.35)),
 ("g4", "E aí, no dia 5 de julho, em Nova Jersey, apareceu a Noruega.", dict(tom=-2)),
 ("g5", "O Brasil teve um pênalti. Bruno Guimarães bateu... e perdeu.", dict(vel=-3, pausa=.35)),
 ("g6", "No segundo tempo, Haaland fez um. E depois fez outro.", dict(diz="No segundo tempo, Ráland fez um. E depois, fez outro.", pausa=.3)),
 ("g7", "Neymar ainda marcou de pênalti nos acréscimos, mas já era tarde. 2 a 1, Brasil eliminado nas oitavas.", {}),
 ("g8", "Neymar saiu de campo chorando, e avisou que o ciclo dele na Seleção terminava ali.", dict(vel=-5, tom=-3, pausa=.4)),
 ("g9", "O Brasil terminou em 11º lugar. Em toda a história das Copas, só foi pior em 1934.", dict(diz="O Brasil terminou em décimo primeiro lugar. Em toda a história das Copas, só foi pior em 1934.")),
 ("g10", "E a taça ficou com a Espanha: 1 a 0 na Argentina, gol de Ferran Torres na prorrogação.", dict(pausa=.2)),
],
"c6": [
 ("h1", "Voltou o Brasileirão, e o campeonato que parecia decidido virou outro.", {}),
 ("h2", "Aqueles 7 pontos do Palmeiras foram sumindo, rodada após rodada.", {}),
 ("h3", "Até que em setembro, contra o Remo, no último lance do jogo, Samuel Lino fez o gol da vitória. O Flamengo assumia a liderança.", dict(pausa=.3)),
 ("h4", "E o calendário guardou o melhor para 21 de novembro: Palmeiras e Flamengo, frente a frente, na casa do Palmeiras. Para o Flamengo, o empate bastava.", {}),
 ("h5", "Arias abriu o placar para o Palmeiras. O título ficava em aberto.", {}),
 ("h6", "Mas no segundo tempo, ele de novo: Samuel Lino. 1 a 1!", dict(vel=4, pausa=.3)),
 ("h7", "Flamengo campeão brasileiro, no estádio do maior rival do ano, com 2 rodadas de antecedência. Leonardo Jardim, que chegou depois daquele 8 a 0, era campeão do Brasil.", dict(pausa=.35)),
 ("h8", "E naquele mesmo dia, em Barranquilla, na Colômbia, outro brasileiro jogava uma final: o Atlético Mineiro, contra o Boca Juniors, pela Sul-Americana.", dict(tom=-1)),
 ("h9", "Deu Boca, 2 a 0. E olha a sequência do Galo: vice da Libertadores em 2024, vice da Sul-Americana em 2025, e vice de novo em 2026. Três finais seguidas, três vices.", dict(pausa=.25)),
],
"c7": [
 ("i1", "O Palmeiras teve só uma semana para engolir aquele empate. Porque no sábado seguinte tinha final de Libertadores.", {}),
 ("i2", "E o caminho até ela foi no limite. Nas quartas, contra a LDU, classificação nos pênaltis, com Carlos Miguel defendendo dois.", dict(vel=-3)),
 ("i3", "Na semifinal, contra o Fluminense, pênaltis de novo. Palmeiras 5 a 3.", {}),
 ("i4", "E na outra semifinal, o Estudiantes tirou o Flamengo dentro do Maracanã. O goleiro Muslera pegou três: Jorginho, Paquetá e Bruno Henrique.", dict(vel=-3, pausa=.35)),
 ("i5", "Final em Montevidéu, no estádio Centenário. Abel Ferreira surpreende e coloca Ramón Sosa de titular.", {}),
 ("i6", "Começo do segundo tempo. Cruzamento na área, desvio de cabeça, e quem aparece para finalizar? Ramón Sosa. 1 a 0!", dict(vel=4, pausa=.3)),
 ("i7", "Palmeiras tetracampeão da Libertadores. Quatro títulos, o mesmo número do Flamengo.", {}),
 ("i8", "E teve gosto de revanche: em 1968, o Palmeiras tinha perdido uma final de Libertadores justamente para o Estudiantes. A conta demorou 58 anos.", dict(pausa=.2)),
],
"c8": [
 ("j1", "Quatro dias depois, última rodada do Brasileirão. Remo e Chapecoense já estavam rebaixados. Faltavam duas vagas, e ninguém queria.", {}),
 ("j2", "O Botafogo tinha passado 37 rodadas sem entrar na zona de rebaixamento. Nem uma vez.", {}),
 ("j3", "Entrou na última. Santos 4, Botafogo 0, com três gols do Cebolinha no primeiro tempo.", dict(pausa=.3)),
 ("j4", "O campeão da Libertadores e do Brasileirão de 2024 caiu, dois anos depois. E lembra quem eu pedi para você guardar? O técnico do Botafogo era o Tite.", dict(pausa=.4)),
 ("j5", "Em Belo Horizonte, o Inter precisava ganhar do Cruzeiro. Chegou a sair na frente, tomou a virada, empatou, e levou o terceiro nos acréscimos. 3 a 2. Inter rebaixado pela segunda vez na história.", {}),
 ("j6", "E o Cruzeiro, aquele lanterna de março? Terminou em terceiro lugar, com 72 pontos. Artur Jorge foi eleito o melhor técnico do campeonato.", dict(pausa=.35)),
 ("j7", "Já em Porto Alegre, o Grêmio fez 1 a 0 no Mirassol, e esse placar salvava os dois. Resultado: o Mirassol ficou tocando a bola atrás, e o Grêmio não apertou. Um jornal espanhol chamou aquilo de vergonha do futebol mundial.", dict(pausa=.3)),
 ("j8", "E teve gigante que passou susto: o Corinthians perdeu 8 jogos seguidos, e apostou em Seedorf, que não treinava um time fazia 7 anos.", dict(diz="E teve gigante que passou susto: o Corinthians perdeu 8 jogos seguidos, e apostou em Sídorf, que não treinava um time fazia 7 anos.")),
 ("j9", "Em 8 jogos, ele perdeu um. O Corinthians terminou em 12º.", dict(diz="Em 8 jogos, ele perdeu um. O Corinthians terminou em décimo segundo.", pausa=.2)),
],
"c9": [
 ("k1", "Quatro dias depois, Brasília. Pela primeira vez, a Copa do Brasil foi decidida em jogo único: Palmeiras contra Grêmio.", {}),
 ("k2", "Flaco López fez de pênalti, Arias fez o segundo, e Wallace descontou. O Palmeiras ainda teve Vitor Roque expulso, mas segurou. 2 a 1.", {}),
 ("k3", "Paulista, Libertadores, Copa do Brasil. Três taças no mesmo ano.", dict(pausa=.25)),
],
"c10": [
 ("l1", "Só que faltava uma. Aquela que o torcedor rival nunca deixa esquecer.", dict(pausa=.3)),
 ("l2", "Em Doha, no Catar, o Palmeiras passou pelo Toluca por 2 a 1. No jogo seguinte, o Mamelodi Sundowns, da África do Sul.", dict(vel=-3, diz="Em Dôha, no Catar, o Palmeiras passou pelo Toluca por 2 a 1. No jogo seguinte, o Mamelôdi Sandauns, da África do Sul.")),
 ("l3", "O Palmeiras mandou duas bolas na trave. A bola não entrou, zero a zero, e a decisão foi para os pênaltis.", {}),
 ("l4", "O goleiro Williams pegou a de Gustavo Gómez... e pegou a de Felipe Anderson. 5 a 4, Palmeiras fora.", dict(vel=-3, pausa=.3)),
 ("l5", "O campeão foi o Paris Saint-Germain. E a piada do Mundial ganhou mais um ano de vida.", dict(pausa=.25)),
],
"c11": [
 ("m1", "Então vamos à conta que eu prometi.", dict(pausa=.25)),
 ("m2", "Flamengo: campeão carioca e campeão brasileiro. No campeonato de 38 rodadas, 82 pontos contra 75 do Palmeiras.", {}),
 ("m3", "Palmeiras: campeão paulista, da Libertadores e da Copa do Brasil. 3 taças contra 2.", {}),
 ("m4", "No confronto direto do Brasileirão, um 3 a 0 do Palmeiras no Maracanã, e um 1 a 1 que deu o título ao Flamengo.", {}),
 ("m5", "Um ganhou o campeonato mais longo. O outro ganhou os mata-matas.", dict(pausa=.35)),
 ("m6", "E o tira-teima já tem data: 24 de janeiro, em Brasília, Flamengo e Palmeiras decidem a Supercopa.", {}),
 ("m7", "Ah, e o Neymar? Renovou com o Santos até o fim de 2027. Essa novela continua.", dict(pausa=.35)),
 ("m8", "Agora é com você: quem foi o dono de 2026, Palmeiras ou Flamengo? Escreve aqui nos comentários, e conta também qual foi o momento do ano para o seu time.", {}),
 ("m9", "Se você chegou até aqui, se inscreve no Resenha FC, porque em 2027 tem mais. Feliz ano novo, e até o próximo jogo!", dict(diz="Se você chegou até aqui, se inscreve no Resenha efe cê, porque em 2027 tem mais. Feliz ano novo, e até o próximo jogo!", pausa=1.6)),
],
}
PUBLICA = dict(id="longo-001", quando="agora",
 titulo="Retrospectiva 2026: o ano mais maluco do futebol brasileiro",
 tags=["retrospectiva 2026", "futebol brasileiro 2026", "flamengo", "palmeiras", "brasileirão 2026", "libertadores 2026", "copa do mundo 2026", "neymar", "botafogo rebaixado", "copa do brasil 2026", "supercopa 2027", "resenha fc"],
 comentario="Quem foi o dono de 2026: 🔴 Flamengo ou 🟢 Palmeiras? E qual foi o momento do ano para o seu time?",
 texto="""Um técnico ganhou de 8 a 0 e foi demitido na mesma madrugada. Uma final teve 23 expulsos. O campeão da América de 2024 caiu para a Série B. E dois times disputaram o posto de dono do ano até o fim. Esta é a retrospectiva 2026 do futebol brasileiro.

Quem foi o dono de 2026, Palmeiras ou Flamengo? Responde nos comentários 👇

CAPÍTULOS
{capitulos}

FONTES
CBF, Agência Brasil, Lance!, Band, CNN Brasil, Itatiaia, Flashscore, Folha de Pernambuco, O Povo, O Liberal, Jornal do Comércio, Tribuna de Jundiaí, Bem Paraná, IstoÉ, A Tarde, A Bola, Trivela, Correio Braziliense, Correio 24 Horas, Jornal do Brasil, ABC do ABC, DCI, Buenos Aires Herald, Primicias, Al Jazeera e Euronews. Fatos conferidos em 25/12/2026.

FOTOS
Das matérias de {fotos}. Direitos dos autores e veículos citados. Link de cada foto: https://github.com/drtheendnl-hash/resenha-fabrica/blob/main/resenha/longo-001/creditos.md

Roteiro e narração com apoio de inteligência artificial. Gráficos, trilha e efeitos gerados por código. Clipes de banco ilustrativos: Mixkit. Escudos para fins informativos. Canal independente, sem ligação com clubes, CBF, CONMEBOL ou FIFA.

#retrospectiva2026 #futebolbrasileiro #flamengo #palmeiras""")
if __name__ == "__main__":
    n = sum(len(t.split()) for v in F.values() for _, t, _ in v); print(n, "palavras;", sum(len(v) for v in F.values()), "falas")
