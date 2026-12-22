# Estudo de formatos de Shorts de futebol que dá para automatizar — 22/12/2026

Busca no YouTube (Brasil) em 22/12, filtros "Shorts" e "esta semana". Views e datas como apareciam na busca. Amostra pequena, escolhida a dedo: serve para achar modelos, não para prever views.

## O que está rendendo

| # | Formato | Exemplo (views, idade) | Como é editado |
|---|---|---|---|
| 1 | **Giro do mercado da bola** (várias notícias num Short) | "GIRO PELO MERCADO DA BOLA" 94 mil (1 d); "AS ÚLTIMAS DO MERCADO DA BOLA" 86 mil (2 d); "Giro rápido pelo mercado da bola" 57 mil (2 d); "MERCADO DA BOLA ATUALIZADO! 20/12" 36 mil (1 d) | Uma notícia a cada 4 a 6 s. Foto do jogador em tela cheia (rosto, sem moldura), escudo de origem ››› escudo de destino no meio, tarja com o nome, legenda grande no meio. Abre com o escudo do clube em close. Título com data do dia. |
| 2 | **Lista curiosa em série** | "Jogadores que MUDARAM de NOME (2)" 465 mil (1 d); parte 1 com 32 mil | Um nome por vez, tela cheia, nome em letra grande no meio, narração curta. Numerado "(2)" e puxa a parte seguinte. |
| 3 | **Tabela/rodada em gráfico** | "BRASILEIRÃO 2027 – 1ª RODADA" 71 mil (1 d); "TABELA DO BRASILEIRÃO 2027: contra quem seu time estreia" 3,9 mil | Fundo de estádio, logo do campeonato, data, cartão "Rodada 1" e confrontos escudo × escudo entrando um por um. Sem foto de pessoa. |
| 4 | **Quiz de 4 fotos com contagem** | "Aos 15 anos quem já era monstro pra marcar gols?" 44 mil (2 d) | Tela em 4 quadros com 4 jogadores, cronômetro no meio (00:05 → 00:00), resposta no fim. Pede para comentar antes da resposta. |
| 5 | **Antigamente x hoje / meme** | "jogadores de hoje x antigamente" 5,2 mil; "começo e final de carreira 😂" 4,3 mil | Humor com comparação lado a lado. |

Curiosidade solta ("Você sabia…") rendeu pouco nesta semana (260 a 3 mil).

## O que copiar e o que não

- **Dá para fazer com o nosso motor:** os formatos 1, 3 e 4 por inteiro (foto de matéria + escudos + `contagem()`/`tabela()` + voz) e o 2 com fotos.
- **Ajustes obrigatórios pelas nossas regras:**
  - no 1, cada notícia precisa de 2 fontes e da palavra certa ("negocia", "proposta", "oficial");
  - no 4, nada de foto de jogador quando menor de idade: trocar por pergunta com adultos (ex.: "Quem fez mais gols em 2026?");
  - no 2, só fotos (os modelos usam trechos de jogo, que nós não baixamos).
- **O que todos têm e nós não tínhamos:** rosto ou escudo enorme na tela inteira desde o 1º quadro; uma mudança de imagem a cada 2 a 4 s; título com data ou número de série; nenhum cartão de "segue o canal".

## Proposta de grade para testar até 28/12 (2 por dia, 10:30 e 18:30)

- 10:30 — **Giro do mercado (formato 1)** com 3 a 4 notícias do dia, título "Mercado da bola 23/12: …". Diário, para virar hábito.
- 18:30 — rodízio: **quiz de 4 fotos (4)**, **tabela/rodada (3)** quando houver calendário, **série curiosa (2)**, resultado/prévia de jogo grande ou meme quando houver.

Peças novas para o motor: `transferencia(escA, escB, nome)` (escudo ››› escudo + tarja), `grade4(fotos, contagem)` e `rodadaCards(jogos)`. Piloto sugerido: 1 giro do mercado com o padrão de edição de 22/12 (foto inteira + 2º plano de rosto).
