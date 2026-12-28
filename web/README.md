# Protótipo da versão web

Protótipo navegável da interface: preparação da turma, debate e encerramento.
Para usar, abra `index.html` no navegador. Não há instalação nem chave de API.

As falas são **exemplos escritos à mão** (`falas_exemplo.js`), não saídas dos
agentes, e não devem ser usadas como dados da pesquisa. Os arquivos baixados
trazem essa marca no nome e no conteúdo.

- `dados.js`: personas e pautas, gerado de `debate_core.py` e `menu.py` por
  `python web/ferramentas/gerar_dados.py`. Não edite à mão.
- `fonte_exemplo.js`: entrega as falas. O sorteio de quem fala segue a regra de
  `debate_core.py`. Na versão com FastAPI, uma classe com os mesmos métodos
  substitui esta e passa a chamar o servidor.
- `app.js`, `index.html`, `estilo.css`: telas e controles.
- `assets/<nome>.png`: retratos originais, usados nos cartões e na transcrição.
  `assets/<nome>-ouvindo.png` e `-falando.png`: as mesmas pessoas com corpo,
  geradas por `python web/arte/corpo_original.py` (requer Pillow e numpy). O
  rosto é o do retrato; braços e mãos vêm do modelo 3D em `arte/anatomia.py`.
