---
name: vigia-resenha
description: Vigia de resultado do Resenha FC. Depois dos jogos grandes, confere se terminou e já produz e publica o vídeo do resultado. Use na tarefa agendada do vigia.
---

# Vigia de resultado do Resenha FC

Objetivo: o vídeo do resultado sair em até ~2 h depois do apito final, só quando vale a pena. Sem jogo relevante encerrado: terminar em silêncio com uma linha ("nada novo às HH:MM"), sem Note e sem mensagem.

1. Leia `CLAUDE.md` e `resenha/agenda.md`. Veja a hora real (Bahia).
2. Procure jogos das últimas 3 horas que já acabaram e que cumprem ao menos um critério: final ou decisão de título, rebaixamento/Z4, jogo de Palmeiras, Flamengo, Corinthians, São Paulo, Santos, Vasco, Grêmio, Inter, Atlético-MG, Cruzeiro, Botafogo, Fluminense, Bahia e Vitória; clássico; jogo de Champions/Libertadores/Copa do Brasil com time brasileiro; resultado que muda a tabela do título ou do Z4; polêmica de arbitragem grande.
3. Confirme o placar final em 2 fontes (GE/ESPN/CBF/Lance/UOL). Jogo em andamento ou prorrogação/pênaltis ainda rolando: não publique; deixe para a próxima rodada.
4. Confira se já saiu vídeo sobre esse jogo (`resenha/metricas/ultimo.json`, kits e branches). Já saiu: não repita.
5. Se valer: siga `produzir-resenha` (kit → render → conferência → publicar `"agora"`). Máximo 1 vídeo por rodada do vigia. Vários jogos ao mesmo tempo (ex.: última rodada com 10 jogos): um vídeo só, com os que decidem.
6. Registre na Central como em `produzir-resenha` e anote em `resenha/agenda.md` o que já foi coberto.
