# Resenha FC — fábrica de Shorts de futebol (@resenhafc-x4i)

Canal de futebol no YouTube, só Shorts verticais de até 1 minuto, narrados por IA e renderizados por código
(motor v3.x em `resenha/motor3/`). Canal: `UClDwf_FdHU0G3lKan-9rZsA`. Dono: Jonatan (Bahia, UTC-3).
**Este repositório é PÚBLICO.** Nunca grave nele segredo, token, telefone, e-mail, dado de pessoa ou receita.
O repositório antigo `fabrica-shorts` não produz mais o Resenha FC (fica só como arquivo). Aqui é a única fonte de verdade.

## Como um Short nasce (tudo automático)

1. **Pauta** (agente `produzir-resenha`): notícia, jogo ou polêmica do dia, com 2 fontes. Confere duplicata (kits, branches, feed RSS).
2. **Kit**: `resenha/kit-<id>/monta.py` + `cena.html` (copie o kit mais recente como modelo; ver `.claude/skills/produzir-resenha`).
   O id é `rfcNNN`, o próximo número livre olhando `resenha/kit-*` na `main` e as branches `resenha/rfc*`. Faça `git push` do kit na `main`:
   se rejeitar, atualize e renumere (é assim que duas sessões não pegam o mesmo número).
3. **Render**: `gh api -X POST repos/drtheendnl-hash/resenha-fabrica/actions/workflows/resenha-v3.yml/dispatches -f ref=main -f 'inputs[kit]=<id>' -f 'inputs[estilo]=tensa' -f 'inputs[voz]=auto' -f 'inputs[base]=main'`.
   Sai a branch `resenha/<id>` com `resenha/publicar/<id>.json` em `"status": "aguardando"` e uma Release.
4. **Conferência**: o agente olha `<id>-conferencia.jpg` e `<id>-previa.jpg` (texto cortado, escudo errado, placar errado, sobreposição). Corrige e roda de novo (no máximo 2 vezes).
5. **Publicação**: o agente muda `status` para `"pronto"` e preenche `quando` (`"agora"` ou horário com fuso `-03:00`) na branch `resenha/<id>`. O push dispara
   o workflow `Resenha FC — publicar`, que envia ao YouTube (trava de canal em `resenha/publicar.py`) e grava `publicado`/`agendado` + `youtube_id`.
6. **Registro**: uma Note na Central de Comando (projeto "Canal YouTube"/Resenha FC) por vídeo, e uma Note de aprendizado quando algo novo for descoberto.

Quem decide a publicação é o agente, dentro das regras abaixo (decisão do Jonatan: "pode publicar direto"). Se qualquer regra não fechar, o Short fica `aguardando` e o agente avisa o Jonatan.

## Regras que não se negociam

- Todo fato tem fonte (no topo do `monta.py`). Placar e resultado só de fonte de jogo encerrado; duas fontes que concordam. Nunca invente número, data, escalação ou citação.
  Quando duas fontes discordam, use a mais oficial e anote.
- Nada de conselho de aposta, investimento ou jurídico. Nada de acusação sem fonte sobre pessoa.
- Sem trecho de transmissão baixado por agente. Clipes: Pixabay, Mixkit e os materiais que o Jonatan colocou na pasta do Drive (risco dele, só no kit rfc043 e nos que ele pedir).
- **Imagens reais (decisão do Jonatan em 03/12/2026, risco dele):** todo Short que fala de jogador, técnico, time ou jogo deve mostrar a foto real da pessoa/lance, não só escudo e ícone.
  Como: bloco `"retratos"` no kit (ver `resenha/motor3/LEIAME.md`), que pega a foto principal de uma matéria JÁ citada nas fontes (com trava de identidade
  `exigir` = nome na legenda/título) e, se falhar, o Commons; peça `retrato()` na cena. Crédito (veículo + link) vai no `creditos.md` e na descrição.
  Regras que continuam: a foto tem que ser da pessoa certa (confira na imagem de conferência; na dúvida, escudo); nada de foto de menor, torcedor ou pessoa privada;
  nada de montagem que sugira o que não aconteceu; sem foto, a cena cai no escudo (nunca deixa de publicar por isso); fotos não ficam no repositório (só no render).
- **Padrão de imagem (decisão do Jonatan em 08/12/2026, após análise do canal):** nenhuma cena é só cartão de texto. Cada cena tem imagem real: foto de matéria já citada nas fontes
  (bloco `"retratos"` + `fundoFoto`/`foto2` na cena) ou clipe de banco. Mínimo de 4 fotos reais distintas por vídeo (não repita a mesma foto em cenas diferentes); escudo é só plano B.
  Clipe de banco pode ir em qualquer cena desde que não mostre time, uniforme ou torcida identificável, com `"excluir": ["fans","crowd","flag"]` na busca (já apareceu torcida suíça num vídeo do Palmeiras); confira o clipe na `conferencia.jpg`.
  Nunca escreva o nome de uma pessoa sobre uma foto sem trava `exigir` com esse nome; foto de time/lance leva legenda genérica. Piloto de referência: `resenha/kit-rfc062/`.
- `"containsSyntheticMedia": true` sempre (já está no `publicar.py`); créditos de imagem na descrição (o kit gera `creditos.md`).
- Cada vídeo traz informação nova. Não repita assunto em menos de 48 h sem fato novo; não reescreva um roteiro com palavras trocadas.
- Todo Short termina com CTA e uma pergunta que convida a comentar (`cta` no kit; varie o pedido).
- Nunca publique em outro canal: se o `publicar.py` recusar por canal errado, pare e avise.
- Nunca mexa em secrets, cobrança, conta do YouTube ou configurações do GitHub. Isso é com o Jonatan.

## MODO RECUPERAÇÃO (22/12/2026 a 29/12/2026) — vale mais que qualquer regra de volume abaixo

Os 4 últimos Shorts (19 e 20/12) tiveram 8 a 15 views: o feed parou de entregar. Diagnóstico em `resenha/auditoria/2026-12-22.md`. Até a reavaliação de 28/12:
- **2 Shorts por dia, às 10:30 e às 18:30 (decisão do Jonatan em 22/12, teste de horário).** O vigia só publica resultado de jogo grande e ocupa um desses 2; nada de 3 por dia.
- **Variar o tipo de conteúdo (decisão do Jonatan em 22/12):** rodízio, nunca o mesmo tipo em dois vídeos seguidos e no máximo 2 resultados em 5 vídeos.
  Tipos: **mercado da bola** (negociação, proposta, contratação, renovação: só com 2 veículos confiáveis; use "negocia", "fez proposta", "está perto" e diga quem informou; "fechou" só com anúncio oficial do clube);
  prévia de véspera com algo em jogo; resultado de jogo grande; meme com lance real (material do Drive); "quem é" (perfil curto de um nome do momento);
  top 3 / ranking com números conferidos; curiosidade ou história do clube; polêmica de arbitragem com a regra explicada. Fora: notícia burocrática sem torcida envolvida.
- **Primeira frase = pergunta ou risco, nunca o resultado.** Movimento nos primeiros 1,5 s.
- **Edição nova (decisão do Jonatan em 22/12):** foto INTEIRA, não meio corpo recortado: use `fotoInteira()` (foto completa sobre a mesma foto desfocada) e só use recorte (`fotoCheia`) como 2º plano de rosto;
  **vídeo junto com foto**: pelo menos 2 cenas com clipe (Pixabay/Mixkit/Commons em `clipes` + `VIDSEG`, sempre com `"excluir": ["fans","crowd","flag","people"]`, sem uniforme ou torcida identificável) ou, nos jogos que o Jonatan deixar no Drive, trecho dele;
  2 planos por cena (`planos()`, corte a cada ~2,5 s); placar/marcador pequeno no canto (`bugTV`) em vez de selo; `manchete()` curta no alto; legenda no meio (`LEG_Y` ~1230); fecho com `fechoLeve()` em vez do cartão de CTA.
  Peças em `resenha/motor3/pecas.js` (v3.2 e v3.3); modelo em `resenha/kit-rfc095/cena.html`.
- **Grade de formatos (decisão do Jonatan em 22/12, estudo em `resenha/auditoria/estudo-formatos-2026-12-22.md`):**
  **10:30 = giro do mercado da bola** (3 ou 4 notícias do dia, cada uma com 2 fontes, uma a cada 5 a 7 s, com `transferencia(escA, escB, nome, y, q, t, 'NEGOCIA'|'PROPOSTA'|'OFICIAL')`; título "Mercado da bola DD/MM: …").
  **18:30 = rodízio**, nunca igual ao 18:30 anterior: quiz de 4 fotos com cronômetro (`grade4` + `cronometro`; só jogadores adultos; resposta conferida em 2 fontes), rodada/tabela em gráfico (`rodadaCards`, `tabela`),
  série curiosa numerada ("Parte 1", "Parte 2"), "quem é", e jogo grande (prévia/resultado) ou meme quando houver. Sem assunto bom com 2 fontes, o slot fica vazio.
- **Variação de edição (decisão do Jonatan em 22/12):** todo kit chama `usarEdicao('tv'|'neon'|'jornal'|'raiz')` no `cena.html` antes de `iniciarPecas`, e nunca repete a edição do vídeo anterior (veja o `usarEdicao` do último kit).
  A edição muda cor, legenda (caixa x contorno), manchete (centro, esquerda sublinhada, faixa inclinada), lado do marcador e o pulo do corte. Varie também a trilha (`estilo` do render: tensa, epica, meme) e a ordem das cenas.
- **Variar o molde:** rodízio de layouts (A cartão com moldura, B tela cheia com foto inteira e vídeo, C gráfico animado de tabela/placar/comparação, D meme). Nunca o mesmo layout em dois vídeos seguidos.
- **Título:** no máximo 1 em 5 com 😳; sem sufixo fixo; durações variadas (18 a 40 s).
- **6 a 8 matérias por kit em `retratos`**, evitando os sites que devolvem 403 (Gazeta Esportiva, brasileirao.com.br, spacemoney); a mesma foto não aparece em duas cenas.
- **Publicação direta de volta (Jonatan, 22/12 08:05: "pode voltar a publicar sem o meu okay"):** o agente publica sozinho, desde que a conferência visual passe e todas as regras acima fechem; se algo não fechar, fica `aguardando` e o agente avisa.
- Mantém: 2 fontes por fato, aviso de conteúdo sintético, créditos de imagem, CTA falado com pergunta, sem vídeo de transmissão baixado por agente.

## Ritmo e grade

- Grade em `resenha/grade.json`: 2 por dia, 10:30 e 18:30 (Bahia; teste desde 22/12, antes 11:30 e 19:30). Resultado de jogo grande vai "agora" (no máximo ~2 h depois do apito final).
- Antes de agendar, veja os `quando` já usados nas branches `resenha/*` (`git ls-remote` + `git fetch`) para não repetir o horário.
- O que a auditoria de 30/11 mostrou (confiança baixa, ver `resenha/auditoria/`): os dois melhores vídeos foram **prévias curtas de evento com prazo**
  (30–40 s, na véspera, 20h30–21h30); regra com dúvida real do torcedor rende bem; resultado pós-jogo retém menos (53–59%) e só vale se o gancho
  não entregar o placar na 1ª frase; nada de dois vídeos do mesmo assunto em 48 h; o payoff vem antes dos 20 s. Views seguem o volume de vídeos e de eventos grandes.

## Mapa do repositório

- `resenha/kit-<id>/` — um Short (roteiro, cenas, clipes, efeitos, dados de publicação).
- `resenha/motor3/` — motor (render, mix, plano, clipes). `LEIAME.md` explica.
- `resenha/motor-longo/` + `resenha/longo-NNN/` — vídeo longo deitado (8 a 10 min). `LEIAME.md` explica. Só com pedido do Jonatan, e só vai ao ar depois que ele assiste e dá o ok.
- `resenha/escudos/` — escudos reais (`<chave>_w.png`); chaves novas entram em `escudos_wiki` no kit.
- `resenha/publicar.py` + workflow `resenha-publicar.yml` — YouTube Data API.
- `resenha/analytics.py` + `resenha-analytics.yml` — métricas diárias em `resenha/metricas/` e retenção em `resenha/relatorios/`.
- `resenha/agenda.md` — jogos e datas que merecem vídeo.
- `resenha/auditoria/AAAA-MM-DD.md` — relatório semanal do auditor.
- `.claude/skills/` — `produzir-resenha`, `vigia-resenha`, `auditor-resenha`.

## Agentes agendados (sessões na nuvem, independentes deste chat)

`Resenha FC — produção diária` (05h, 2 vídeos do dia), `Resenha FC — vigia de resultado` (depois dos jogos),
`Resenha FC — auditor semanal` (segunda cedo). Cada um registra o que fez na Central e só avisa o Jonatan quando há algo a dizer.
