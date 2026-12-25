# Motor do vídeo longo (deitado, 1920x1080)

Primeiro uso: `resenha/longo-001` (Retrospectiva 2026, 10min10, 25/12/2026). Roda numa sessão na nuvem (2 processos, cerca de 12 minutos de render).

1. **Roteiro**: `longo-NNN/roteiro.py` (capítulos, falas, ritmo da voz, trilha por capítulo e dados de publicação). Duas fontes por fato, anotadas em `fontes.md`.
2. **Fotos**: `fotos.txt` com `nome URL-da-matéria`; em uma pasta de trabalho com `cand/` vazia, `python3 pega.py fotos.txt` baixa a foto principal de cada matéria e `python3 fotos.py` prepara as versões de tela e desfocadas em `w/`. Olhe todas antes de usar: pessoa certa, sem logo de TV, sem print. As fotos não vão para o repositório.
3. **Escudos**: `w/esc/<chave>.png` (os do repositório ou a imagem do artigo da Wikipédia; com calma, a API limita pedidos).
4. **Clipes**: Mixkit com licença livre (confira na página do clipe; vários são "Restricted") em quadros: `ffmpeg -i clipe.mp4 -vf scale=1920:1080,fps=30 -q:v 3 w/v/<nome>/%04d.jpg`, e a quantidade de quadros de cada um em `w/clipes.js` (`window.NCLIPE={nome:n}`).
5. **Voz**: `python3 voz.py <roteiro> w` (Antonio, com o tempo de cada palavra). `python3 plano.py <roteiro> w` monta a linha do tempo e a legenda.
6. **Cenas**: `longo-NNN/cenas.js`. `fala(id, [[âncora, plano]], [[início, fim, desenho]])`; a âncora é uma palavra da fala (`'gol'`, ou `'gol#2'` para a segunda vez). Cuidado com palavra que se repete na frase.
   Planos: `F` foto cheia, `Q` foto inteira, `D` tela dividida, `C` clipe, `G` gráfico, `MONT` sequência rápida. Peças: `placar`, `tarja`, `grita`, `carimbo`, `selo`, `barras`, `confronto`. Fim `'prox'` = até o próximo plano, `'linha'` = até a próxima fala.
7. **Conferência**: links de `motor.js`, `cenas.js` e `cena.html` dentro de `w/`; `node render.mjs $PWD/w stills 12.5 40 ...` antes do render.
8. **Render**: `node render.mjs $PWD/w video c0 c1 ...` (um arquivo por capítulo; dá para rodar dois processos). Para mudar uma cena, apague só o `w/seg/<capítulo>.mp4`.
9. **Som e emenda**: `bash junta.sh <roteiro> w saida.mp4` (voz na frente, trilha gerada por código cerca de 16 dB abaixo, -14 LUFS).
10. **Capa e pacote**: `node capa.mjs w <roteiro>/capa.js capa.jpg` e `python3 pacote.py <roteiro> w cand.json saida.mp4 capa.jpg`.
11. **Publicação**: na branch `resenha/<id>`, os pedaços do vídeo, a capa e `resenha/publicar/<id>.json` com `"tipo": "longo"` (a sessão não cria Release; o GitHub recusa arquivo acima de 100 MB). Só vira `"pronto"` com o ok do Jonatan.
