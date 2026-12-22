# Motor Resenha FC v3 (22/11/2026)

Evolução do motor v2 (que vive na branch `resenha/rfc028`). O v2 continua igual; o v3 mora na `main`, em `resenha/motor3/`,
e é usado pelo workflow **Resenha FC · Short (motor v3)** (`.github/workflows/resenha-v3.yml`).

## O que mudou em relação ao v2

| Área | v2 | v3 |
|---|---|---|
| Troca de cena | flash branco de 0,12 s | faixa diagonal na cor do time, flash de luz ou glitch (`TRANS` na cena) + punch-in de 7% |
| Troca de clipe | corte seco (concat) | transição `xfade` de 0,28 s centrada no corte (deslize, zoom, desfoque, círculo…) |
| Movimento | zoom in/out | zoom + pan lateral alternados, nitidez, vinheta e cor por time (`grade`: vermelho/verde/azul/neutro) |
| Impactos | só som | tremor de tela nos impactos (`IMP`, preenchido sozinho pelo `plano`) |
| Acabamento | — | barra de progresso no topo, grão de filme, legenda com a palavra-chave em caixa amarela |
| Clipes | lista fixa por nome, sem conferência | busca por cena no Pixabay com filtro de tags (exige contexto de futebol, descarta outro esporte/animação/criança), sem repetir clipe, reserva da biblioteca conferida, **folha `conferencia.jpg`** |
| Som | mono, efeitos secos | estéreo; ambiente de estádio; whoosh automático em toda troca de cena e de clipe; reverb nos efeitos; sidechain na trilha; `pausa` antes do impacto; efeitos novos (`impacto`, `torcida`, `ooh`, `subida`, `reverso`, `cartao`, `camera`, `coracao`, `apito3`) |
| Kit | ~270 linhas copiadas a cada vídeo | `monta.py` só com o conteúdo (falas, clipes, efeitos, publicação); o resto está em `kit.py` |

Biblioteca antiga (`work/resenha/videos`): `noite_2` (estante no deserto), `noite_3` (cúpula de prédio), `torcida_3` (mulher no notebook)
e `gol_1` (crianças) estão **bloqueados** em `kit.py` — não têm a ver com futebol e chegaram a entrar no rfc029.

## Como fazer um Short novo

1. Copie `resenha/kit-rfc030/` para `resenha/kit-<id>/` e troque: `linhas` (uma fala por cena), `clipes` (buscas por cena com
   vídeo de fundo — as cenas em `VIDSEG` no `cena.html`), `efeitos`, `escudos` (códigos de `resenha/escudos/*_w.png`) e `publicar`.
2. No `cena.html`: `LEG` (mesmas falas + palavra-chave), uma função por cena, `ACENTO` (cor da transição) e `TRANS` (estilo).
   Elementos prontos no `base.js`: `selo`, `carimbo`, `faixaNome` (tarja de nome), `relogio` (minuto do lance), `aspas` (citação),
   `cartao`, `contar`, `emoji`, `legenda`.
3. Actions → **Resenha FC · Short (motor v3)** → Run workflow com `kit = <id>`.
4. O vídeo, a prévia e a `conferencia.jpg` saem numa Release e na branch `resenha/<id>` com `resenha/publicar/<id>.json` em
   `"status": "aguardando"`. **Nada vai ao YouTube** até o Jonatan aprovar e o status virar `"pronto"` (o workflow
   "Resenha FC — publicar" dessa branch envia).

## Rodar à mão (mesma ordem do workflow)

```
python main/resenha/kit-<id>/monta.py preparar | assets | narra
python main/resenha/motor3/prep.py work/resenha/motor3/<id> work/resenha/narracao/<id>
python main/resenha/kit-<id>/monta.py plano
python main/resenha/motor3/fundo.py work/resenha/motor3/<id>
node main/resenha/motor3/render.mjs $PWD/work/resenha/motor3/<id> stills 1.5 6.2   # conferir quadros
node main/resenha/motor3/render.mjs $PWD/work/resenha/motor3/<id>
python main/resenha/motor3/mix.py work/resenha/motor3/<id> tensa
```

Regras que continuam: sem trecho de transmissão (Content ID); foto só do Commons com licença conferida; sem foto de
jogador/técnico (**liberado em 03/12/2026**: ver "Retratos reais" abaixo); todo fato com fonte no topo do `monta.py`; aviso de conteúdo sintético na publicação.

## CTA no fim de todo Short (decisão de 23/11/2026)

Todo Short novo feito com `pecas.js` termina sozinho com uma cena de CTA (curtir 👍 / seguir 🔔 / compartilhar 📲,
selo "é de graça · não precisa de cartão" e, no "seguir", o botão INSCREVER-SE). A fala entra na narração.
Escreva no kit uma fala ligada ao roteiro, variando o pedido entre os vídeos:

```python
"cta": {"tipo": "compartilhar", "fala": "Manda pro amigo que jura que gol de lateral vale. É de graça e ajuda o canal."},
```

`tipo`: `seguir`, `curtir`, `compartilhar` ou `todos`. Sem `cta` no kit entra um texto padrão (alternado pelo id);
`"cta": False` desliga. Kits com cena própria sem `iniciarPecas` (rfc030, rfc031) não recebem o CTA.

## v3.1 (29/11/2026) — acabamento de transmissão esportiva

Saiu da análise de retenção do canal (relatório de 29/11): o gancho e o visual decidem se o público continua no Short.

- **Legenda palavra a palavra** (`base.js`): a palavra falada acende em amarelo com um pulo curto; a palavra-chave continua na caixa amarela. O tempo de cada palavra é proporcional às letras dentro do bloco (não há marcas de tempo reais da voz).
- **`tabela(linhas, y, q, {qZ, qT, troca})`** (`pecas.js`): classificação animada, linhas em cascata, linha do Z4 que acende em vermelho (`qZ` de 0 a 1) e troca de posição animada entre dois times (`troca:[codA,codB]`, `qT`). `linhas = [{pos,cod,nome,pts,dest}]`. Usar só dados conferidos com fonte.
- **`placarTV(a,b,siglaA,siglaB,golsA,golsB,tempo,q)`**: placar fixo no canto, estilo de transmissão.
- **`barraComparar(y,rotA,rotB,valA,valB,max,q)`**: duas barras que crescem lado a lado.

Fundo visual: continua valendo "sem trecho de transmissão" e "foto só do Commons com licença conferida". Vídeo ou imagem tirados da internet, mesmo de 2 segundos, não entram: o Content ID reconhece trechos curtos e o canal fica sujeito a bloqueio ou strike.

## Retratos reais (03/12/2026): foto de jogador, técnico, time e jogo

Decisão do Jonatan: o Short mostra a imagem verdadeira de quem é citado, por conta e risco do canal. No `CFG` do kit:

```python
"retratos": {
  "pedro":   {"materia": ["https://www.flashscore.com.br/noticias/...", "https://outro-veiculo/..."], "exigir": ["pedro"], "q": "Pedro Guilherme Flamengo"},
  "viveros": {"materia": ["https://..."], "exigir": ["viveros"]}
}
```

- `materia`: URLs de matérias que já são fontes do vídeo; o motor baixa a foto principal (og:image) e tenta a próxima URL se vier logo ou imagem pequena (<600 px).
- `exigir`: trava de identidade. A legenda da foto (og:image:alt) ou o título da matéria precisa conter um desses termos, senão a matéria é descartada.
  Flashscore traz legenda descritiva ("Pedro fez dois gols…"), por isso funciona bem; veículos sem legenda dependem do título.
- `q` (opcional): busca no Wikimedia Commons (licença conferida) se nenhuma matéria servir. `"ordem": ["commons","materia"]` inverte a prioridade.
- Na cena: `retrato('pedro', x, y, w, h, q, 'PEDRO', cor, 'fla')`; o último argumento é o escudo usado se a foto não vier. Liste o nome em `iniciarPecas([...])`.
- Sempre confira o rosto na imagem de conferência antes de publicar. Lance de jogo (foto da partida) entra do mesmo jeito: `retratos` + `fundoFoto(nome, u)` ou `retrato(...)`.
- Sites que dão 403 para robô (ex.: band.com.br, bemparana.com.br) são pulados; use outras matérias.

## Padrão de imagem (08/12/2026)

Análise do canal (Studio + métricas): 56,7% dos espectadores deslizam, cada vídeo para perto de 1.000 views e os quadros eram cartões de texto sobre fundo escuro. Novo padrão:
toda cena com imagem real. `kit-rfc062` é o piloto (fotos de matérias das fontes, `foto2()` com crossfade entre duas fotos na mesma cena, clipes de banco em cenas genéricas).
Busca de clipe aceita `"excluir": [tags]` (ex.: `["fans","crowd","flag"]`). Lições do piloto: o clipe de banco "soccer fans" trouxe torcida suíça (errado para Palmeiras); foto de jogador de outro time sob um nome
errado é o risco principal, por isso nome só com `exigir`; `texto(s, y, q, tam, cor, borda)` recebe y e não x.

## v3.2 e v3.3 (22/12/2026) — edição variada e formatos do estudo

- `fotoInteira(n,u,{z0,z1,dx,dy,y})`: foto completa sobre a mesma foto desfocada (nada de meio corpo). `fotoCheia(n,u,{z0,z1,fx0,fy0,fx1,fy1})`: recorte em tela cheia, use como 2º plano de rosto.
- `planos(u,[[0,f1],[.5,f2]])`: 2 ou mais planos na mesma cena, com corte seco e pulinho de zoom. `veuLeve()`, `bugTV(texto)`, `manchete(s,y,q,cor,tam)`, `statusMercado(s,cor,y,q)`, `fechoLeve(t,u,pergunta)`.
- `usarEdicao('tv'|'neon'|'jornal'|'raiz')`: preset de edição (cor, legenda, manchete, lado do marcador, pulo do corte). Chame antes de `iniciarPecas`; não repita o do vídeo anterior.
- `transferencia(escA,escB,nome,y,q,t,stat)`: escudo ››› escudo + tarja do nome (giro do mercado). `grade4(fotos,rotulos,u,escolha,qEsc)` + `cronometro(total,t0,t,q)`: quiz de 4 quadros.
  `rodadaCards([[escA,'NOME A',escB,'NOME B'],...],y0,u)`: confrontos entrando um por um.
- Cena com vídeo de banco: ponha o índice em `VIDSEG` e a busca em `clipes` no `monta.py`; na função da cena, desenhe a foto só `if(!temVideo())`.
