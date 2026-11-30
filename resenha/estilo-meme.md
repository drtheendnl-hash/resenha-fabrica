# Estilo "meme de lance" do Resenha FC (referência: pasta do Drive "MODELOS VIDEOS MEMES", 30/11/2026)

Os três modelos do Jonatan (série "Esse dia foi LOUCO", Roberto Carlos x França, Fluminense x Botafogo) seguem a mesma receita.
Medido em 30/11: 17 a 21 s, 720x1280, 30 fps, volume de -7 a -9 LUFS (o nosso padrão é -14).

## Receita visual
- **Lance em tela cheia vertical** (corte 9:16 do jogo), sem moldura. Cortes secos, com repetição em zoom do momento-chave (replay do mesmo lance em close, 2 a 3 vezes).
- **Placar fixo no topo**: escudo, "1 x 1", escudo, números grandes brancos com contorno preto. **O placar muda na hora do gol** (0 x 0 vira 1 x 0 no frame da bola na rede).
- **Legenda palavra por palavra no meio da tela**: texto amarelo, negrito, contorno preto, uma ou duas palavras por vez, em sincronia com a fala; palavra de impacto em MAIÚSCULA e maior ("ROBÃO!", "PRESENÇA!", "BRINCADEIRA!", "ACREDITO!").
- Gírias e humor de torcedor; a fala comenta o lance como se fosse um amigo narrando, não uma matéria.
- Marca d'água pequena embaixo (a do autor original; no nosso vídeo vai a do Resenha FC).

## Áudio
- Os modelos têm voz humana de humorista falando por cima do lance (as gírias das legendas: "véi", "bagulho dá lapada", "oxi kkkk"). **Essa voz e esse texto são de outra pessoa (marca @kmargol): não reaproveitamos o áudio deles**, só o estilo.
- No nosso: narração original (Gemini Cruz ou Antonio) com tom de resenha, falas curtas de 2 a 4 palavras, efeitos de impacto no gol (vineboom, impacto, torcida) e o som ambiente do próprio lance.

## Para fazer um
1. O trecho do lance (5 a 15 s) na pasta do Drive "Resenha FC · Materiais para corte" (risco aceito pelo Jonatan para trechos de transmissão; o agente nunca baixa transmissão).
2. Kit `resenha/kit-<id>/` com `externos` apontando para o trecho, placar de topo em `cena.html`, `LEG` palavra por palavra e falas originais.
3. Conferir: placar muda no frame do gol, legenda legível na zona segura, duração 15 a 25 s.
