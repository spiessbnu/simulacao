# Simulação de Sala de Aula com Agentes Baseados em LLMs

Protótipo experimental desenvolvido na Universidade Regional de Blumenau (FURB) para simular debates sobre temas sociais em uma sala de aula virtual, com agentes que representam professores e estudantes com diferentes personas. O projeto explora o uso de Grandes Modelos de Linguagem (LLMs) para apoiar a reflexão sobre interações pedagógicas e mediação de conflitos na formação inicial docente.

## Funcionamento

A aplicação utiliza Python, uma interface gráfica em PyGame e a API da OpenAI com o modelo `gpt-4o-mini`. A orquestração dos agentes é implementada no próprio código, com personas definidas por prompts, seleção de falantes ponderada pela iniciativa e participação e contexto composto pelas seis falas mais recentes.

O usuário seleciona um professor e quatro estudantes, escolhe o tema e configura o número de rodadas. Os temas disponíveis incluem imigração, voto obrigatório, cotas raciais e sociais e desenvolvimento tecnológico.

## Estrutura

- `menu.py`: interface inicial, configurações e seleção dos personagens.
- `debate_core.py`: personas, temas, geração dos diálogos e apresentação do debate.
- `assets/`: imagens dos personagens e da interface.
- `requirements.txt`: dependências do projeto.

## Execução

Em um ambiente local com Python e interface gráfica, clone o repositório e execute:

```bash
git clone https://github.com/spiessbnu/simulacao.git
cd simulacao
python -m pip install -r requirements.txt
python menu.py
```

Informe uma chave válida da API da OpenAI na tela **Configurações** ou disponibilize-a previamente na variável de ambiente `OPENAI_API_KEY`. A geração dos diálogos requer conexão à internet e pode gerar custos de uso da API. Execute o programa a partir da pasta do repositório para carregar os arquivos de `assets/`.

Durante o debate, use o mouse ou a barra de espaço para avançar, `Ctrl+C` para copiar a fala exibida e `Esc` para sair do debate.

## Versão web

Há também uma versão para o navegador, com a mesma lógica: no Windows, dê dois cliques em `iniciar.bat`. Detalhes em [LEIA-ME-WEB.md](LEIA-ME-WEB.md).

## Contexto da pesquisa

O projeto é apresentado no artigo *Simulação de Sala de Aula com Agentes Baseados em Large Language Models: um experimento preliminar*. A avaliação exploratória identificou coerência temática e diferenciação estilística básica entre personas, mas também limitações na incorporação recíproca de argumentos e tendência à convergência discursiva. Trata-se de um protótipo de pesquisa, cuja eficácia pedagógica ainda demanda avaliação específica.

## Financiamento e equipe

O projeto foi financiado por meio do **PIBIT CNPq**, no âmbito do **projeto FURB 150/2024 — Simulação de Conflitos Sociais em Ambiente de Sala de Aula com Agentes Baseados em Large Language Models (LLMs)**.

- **Coordenador:** Maiko Rafael Spiess — [mspiess@furb.br](mailto:mspiess@furb.br).
- **Bolsistas:** Laura Soares Möller e Christian Schneider de Azevedo.
