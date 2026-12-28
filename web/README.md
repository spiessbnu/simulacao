# Página da versão web

Instruções de uso em [LEIA-ME-WEB.md](../LEIA-ME-WEB.md). A página depende do
servidor em `servidor/`; abrir `index.html` diretamente não funciona.

- `dados.js`: personas e pautas, gerado de `debate_core.py` e `menu.py` por
  `python web/ferramentas/gerar_dados.py`. Não edite à mão.
- `fonte_servidor.js`: conversa com o servidor.
- `app.js`, `index.html`, `estilo.css`: telas e controles.
- `assets/<nome>.png`: retratos originais, usados nos cartões e na transcrição.
  `assets/<nome>-ouvindo.png` e `-falando.png`: as mesmas pessoas com corpo,
  geradas por `python web/arte/corpo_original.py` (requer Pillow e numpy). O
  rosto é o do retrato; braços e mãos vêm do modelo 3D em `arte/anatomia.py`.
