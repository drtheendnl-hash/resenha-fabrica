---
name: auditor-resenha
description: Auditor semanal do Resenha FC. Cruza métricas, retenção e formato dos Shorts da semana, explica o que funcionou e propõe mudanças. Use na tarefa agendada de segunda ou quando pedirem "auditoria do Resenha".
---

# Auditor semanal do Resenha FC

1. Leia `CLAUDE.md`, as Notes da Central com a tag `memoria-resenha-fc` e o relatório anterior em `resenha/auditoria/`.
2. Dados: `git pull`; dispare a coleta se `resenha/metricas/ultimo.json` tiver mais de 24 h (`gh api -X POST repos/drtheendnl-hash/resenha-fabrica/actions/workflows/resenha-analytics.yml/dispatches -f ref=main` e espere ~1 min). Sem o Actions, busque o feed RSS `https://www.youtube.com/feeds/videos.xml?channel_id=UClDwf_FdHU0G3lKan-9rZsA` (views e curtidas).
   Se `resenha/relatorios/analytics.md` existir e o `nivel` das métricas for `analytics`, use retenção (% assistido, duração média, inscritos ganhos, origem do tráfego). Se não, diga na primeira linha que a retenção não está disponível.
3. Para cada Short dos últimos 7 dias (e os 3 melhores/piores de antes): id, tema, tipo (resultado, decisão, polêmica, regra, curiosidade, humor), horário, idade em horas, views, curtidas por mil views, % assistido (se houver) e o que o vídeo fez no 1º segundo. Veja os quadros (`resenha/publicar/<id>-previa.jpg` nas branches).
   Compare por idade: não compare vídeo de 7 h com vídeo de 7 dias.
4. Explique o PORQUÊ com hipóteses separadas do que é fato; informe n e confiança. Nunca declare causa sem teste; proponha como medir.
5. Relatório em `resenha/auditoria/AAAA-MM-DD.md`: resumo em 5 linhas, tabela, o que subiu, o que caiu, até 5 propostas (pelo menos 1 ousada) com problema, evidência, mudança, como medir, e "manter sem mexer".
6. Grave aprendizados na Central (tag `memoria-resenha-fc`, tipo observação/hipótese, com confiança, limites e data de reavaliação).
7. Faça commit e push do relatório na `main`. Não aplique mudanças de formato sem o ok do Jonatan, e nunca mexa em vídeos já agendados, secrets ou na conta do YouTube.
8. Termine com o resumo e as propostas numeradas, perguntando "Quais propostas eu aplico?".
