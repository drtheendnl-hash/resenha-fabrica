---
name: produzir-resenha
description: Produz e publica Shorts do Resenha FC de ponta a ponta (pauta, kit, render no GitHub Actions, conferência e publicação). Use na tarefa diária de produção e quando pedirem "faz o vídeo de hoje".
---

# Produzir Shorts do Resenha FC

Leia antes: `CLAUDE.md` (regras e fluxo; **se houver a seção MODO RECUPERAÇÃO, ela manda sobre o volume, os temas, o molde visual e a publicação direta abaixo**) e `resenha/motor3/LEIAME.md`. Hoje (data real da sessão) manda; confira com `date` e fuso Bahia (UTC-3).

## 1. Situação
1. `git pull`; `git ls-remote --heads origin 'resenha/*'` e `ls resenha/kit-*` para achar o maior `rfcNNN` (próximo = maior + 1).
2. Veja o que já saiu e o que está agendado: `resenha/metricas/ultimo.json` (últimos vídeos) e os `quando` dos `resenha/publicar/*.json` nas branches (`git fetch origin 'refs/heads/resenha/*:refs/remotes/origin/resenha/*'`).
3. Leia `resenha/agenda.md` e o último `resenha/auditoria/*.md` (o que funcionou). Leia na Central as Notes com a tag `memoria-resenha-fc`.

## 2. Pauta (1 ou 2 vídeos por rodada)
- Pesquise na web as últimas 24–48 h: resultados, jogos de hoje/amanhã, polêmicas, Brasileirão (Z4, título, última rodada), Copa do Brasil, Libertadores, Europa e brasileiros lá fora.
- Critério (auditoria): assunto quente e concreto, com time ou pessoa que o torcedor conhece, número ou placar nos primeiros 3 s, e um objeto visível (escudo, taça, placar, estádio).
- Duas fontes que concordam em cada fato. Jogo ainda rolando: não publique placar parcial. Sem 2 fontes, o fato não entra.
- Descarte o que repete assunto das últimas 48 h sem fato novo.

## 3. Kit
- Copie o kit mais recente (`resenha/kit-rfc043/` é a referência do motor v3.1) para `resenha/kit-<id>/`.
- `monta.py`: troque `id`, `linhas` (uma fala por cena, 6 cenas, até ~42 s no total, números por extenso na fala), `escudos` (chaves existentes em `resenha/escudos/*_w.png`) e `escudos_wiki` (`{"chave": "Título do artigo da Wikipédia"}` para clube novo), `clipes` (buscas Pixabay por cena + `reserva` mixkit), `efeitos`, `cta`, `quando` e `publicar` (título com até 70 caracteres + emoji + hashtags, descrição com fontes e créditos, tags).
- Fontes no docstring do topo do `monta.py`, com data.
- `cena.html`: uma função por cena, `LEG` com as mesmas falas + palavra-chave, `RR/VZ` podem ficar como estão (o motor reescreve), `iniciarPecas([...])` com as chaves dos escudos usados.
- Não use `externos` (clipes externos) por conta própria.
- **Imagens reais (liberado pelo Jonatan em 03/12/2026):** quando o vídeo cita jogador, técnico, time ou jogo, ponha a foto real. No `CFG` use `"retratos"` com 1 a 3 URLs de matérias que já são fontes
  e `"exigir"` (nome na legenda/título), e na cena a peça `retrato(...)` (detalhes em `resenha/motor3/LEIAME.md`, seção "Retratos reais"). Procure as URLs com WebSearch; prefira Flashscore (legenda descritiva).
  Escudo e foto convivem: o escudo é o plano B se a foto não vier.
- **Padrão de imagem (08/12/2026):** nenhuma cena só com cartão de texto. Mínimo de 4 fotos reais distintas por vídeo (uma por cena; `retratos` com várias matérias das fontes, uma por foto) e
  `foto2(a,b,u,t,tom)` no `cena.html` do `kit-rfc062` (fundo com 2 fotos em crossfade) como modelo. Clipe de banco só em cena que não cita time/jogador, com `"excluir": ["fans","crowd","flag"]`.
  Nome de pessoa sobre a foto só com `exigir` do nome; foto de time ou lance leva legenda genérica. Foto de site que dá 403 é pulada: use outra matéria. Confira tudo na `conferencia.jpg` e na `previa.jpg`.
- Salve no `main`: `git add resenha/kit-<id> && git commit -m "rfcNNN: <tema>" && git pull --rebase origin main && git push origin HEAD:main`. Se rejeitar por número, renumere.

## 4. Render
```
gh api -X POST repos/drtheendnl-hash/resenha-fabrica/actions/workflows/resenha-v3.yml/dispatches \
  -f ref=main -f 'inputs[kit]=<id>' -f 'inputs[estilo]=tensa' -f 'inputs[voz]=auto' -f 'inputs[base]=main'
```
Estilos de trilha: `tensa` (decisão, Z4, polêmica), `epica` (título, taça), `meme` (humor). Acompanhe com
`gh api 'repos/drtheendnl-hash/resenha-fabrica/actions/runs?per_page=5' --jq '.workflow_runs[]|[.id,.status,.conclusion,.display_title]|@tsv'`
(espere entre 4 e 12 minutos; verifique a cada ~60 s). Se falhar, leia o log do job
(`gh api repos/drtheendnl-hash/resenha-fabrica/actions/runs/<id>/jobs`) e corrija o kit; no máximo 2 tentativas.

## 5. Conferência (obrigatória)
`git fetch origin resenha/<id>` e leia `resenha/publicar/<id>-conferencia.jpg` e `<id>-previa.jpg` com a ferramenta Read (imagem). Confira: texto cortado ou sobreposto, escudo certo,
placar e datas iguais ao roteiro, legenda legível, a foto de cada pessoa é mesmo dela (confira o rosto/camisa com a legenda da fonte; na dúvida, troque por escudo), sem foto de menor ou torcedor identificável, CTA no final. Falhou: corrija `cena.html`/`monta.py` na `main` e rode de novo.
Duração entre 20 e 59 s.

## 6. Publicar
Na branch `resenha/<id>`, edite `resenha/publicar/<id>.json`: `"status": "pronto"` e `"quando"`:
- Resultado de jogo grande ou notícia do dia: `"agora"`.
- Demais: próximo horário livre da grade (`resenha/grade.json`), com `-03:00`.
`git commit -m "<id>: aprovado, <quando>" && git push origin resenha/<id>`. O workflow `Resenha FC — publicar` envia. Espere ele terminar e confira que o JSON ganhou `youtube_id`.
Se o envio falhar por cota ou token: pare, não tente de novo em laço, e avise o Jonatan.

## 7. Registro
- Note na Central (app 6ab644c0601747020a772aaf, entidade Note, project_id 6af1e9309a736cb6975fb8e9): título "Resenha FC <id> publicado/agendado: <título>", conteúdo com o link do vídeo, fontes, horário e o que foi decidido.
- Se aprendeu algo (formato que rendeu, falha do motor, regra nova), Note com tag `memoria-resenha-fc`.
- Termine com um resumo curto ao Jonatan (o que saiu, quando, link). Sem nada novo: uma linha.
