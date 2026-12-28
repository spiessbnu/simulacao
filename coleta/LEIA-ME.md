# Coleta de referência com o gpt-4o-mini

Gera 20 debates (4 pautas × 5 repetições), com 25 falas geradas cada, usando a lógica de `debate_core.py` sem alteração. A turma é a do Quadro 3 do artigo: Luciana, Vinicius, Lucas, Mariana e Sofia.

**Prazo:** a OpenAI desliga o `gpt-4o-mini` em 14/1/2027.

## Como rodar

No Windows, dê dois cliques em `coletar.bat` e cole a chave quando for pedida. Em outros sistemas:

```bash
python -m pip install -r requirements.txt
python coletar.py
```

A chave não aparece na tela e não é gravada. Se a coleta parar, rode de novo: os debates prontos são mantidos.

## Resultados

Na pasta `resultados/`: um `.json` completo e um `.txt` legível por debate, e `falas.csv`, com uma linha por fala.

## Decisões metodológicas

- **Turma fixa:** assim, as diferenças entre debates vêm da pauta e do acaso, não da composição da turma. Os resultados não se generalizam para outras turmas.
- **Cinco repetições:** permitem ver a variação entre execuções, mas são poucas para testes estatísticos fortes.
- **Semente:** fixa o sorteio de falantes, não o texto do modelo. Com a mesma semente, outro modelo pode ser comparado com a mesma ordem de falas.
- **Unidade de análise:** as falas de um debate dependem umas das outras. Em comparações, trate o debate como unidade, ou use um modelo com efeito por debate.
