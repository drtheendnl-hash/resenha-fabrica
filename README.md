# Resenha FC - fábrica de Shorts (motor v3)

Fábrica automática de Shorts de futebol do canal Resenha FC. O vídeo é desenhado e renderizado por código (HTML canvas + ffmpeg); a narração é gerada por IA.

Como funciona: cada Short é um kit em resenha/kit-<id>/ (monta.py com o roteiro, os clipes e os dados de publicação; cena.html com os gráficos). O workflow "Resenha FC · Short (motor v3)" monta o vídeo e guarda numa Release e numa branch com status "aguardando". Nada vai ao YouTube sem aprovação: só quando o status vira "pronto" o workflow "Resenha FC — publicar" envia.

Chaves (Secrets do repositório, nunca no código): GEMINI_API_KEY, PIXABAY_API_KEY, RFC_YT_CLIENT_ID, RFC_YT_CLIENT_SECRET, RFC_YT_REFRESH_TOKEN.

Créditos: clipes ilustrativos do Pixabay (Pixabay Content License); escudos de clubes usados em caráter editorial/informativo; narração com voz de IA.
