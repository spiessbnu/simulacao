# Coleta de referência com o gpt-4o-mini

Gera 20 debates (4 pautas × 5 repetições), com 25 falas geradas cada, usando a lógica de `debate_core.py` sem alteração. A turma é a do Quadro 3 do artigo: Luciana, Vinicius, Lucas, Mariana e Sofia.

**Prazo:** a OpenAI desliga o `gpt-4o-mini` em 14/1/2027.

## Como rodar

No Windows, dê dois cliques em `coletar.bat` e cole a chave quando for pedida. Em outros sistemas:

```bash
python -m pip install -r requirements.txt
python coletar.py
```

A chave aparece na tela ao ser colada, mas não é gravada em arquivo. Feche a janela ao terminar. Se a variável de ambiente `OPENAI_API_KEY` estiver definida, o script a usa e não pede a chave. Se a coleta parar, rode de novo: os debates prontos são mantidos.

## Resultados

Na pasta `resultados/`: um `.json` completo e um `.txt` legível por debate, e `falas.csv`, com uma linha por fala.

## Decisões metodológicas

- **Turma fixa:** assim, as diferenças entre debates vêm da pauta e do acaso, não da composição da turma. Os resultados não se generalizam para outras turmas.
- **Cinco repetições:** permitem ver a variação entre execuções, mas são poucas para testes estatísticos fortes.
- **Semente:** fixa o sorteio de falantes, não o texto do modelo. Com a mesma semente, outro modelo pode ser comparado com a mesma ordem de falas.
- **Unidade de análise:** as falas de um debate dependem umas das outras. Em comparações, trate o debate como unidade, ou use um modelo com efeito por debate.

## Segunda coleta: gpt-6-luna

`coletar_luna.bat` (ou `python coletar_luna.py`) repete os 20 debates com o `gpt-6-luna` e grava em `resultados-luna/`, no mesmo formato. A pasta `resultados/` não é alterada.

- **O que é igual:** pautas, turma, rodadas, memória, prompts, temperatura e sementes. Cada debate tem a mesma ordem de falantes do seu par no `gpt-4o-mini`, o que permite comparar par a par.
- **O que muda além do modelo:** `reasoning_effort="none"`. O `gpt-6-luna` raciocina por padrão e só aceita temperatura com o raciocínio desligado.
- **Limites:** a comparação vale para o `gpt-6-luna` sem raciocínio, não para a configuração padrão. A mesma temperatura também não garante a mesma variabilidade em modelos diferentes. Como cada fala depende das anteriores, os textos se afastam ao longo do debate: compare debates, não falas isoladas.

## Terceira coleta: gpt-6-luna com raciocínio

`coletar_luna_raciocinio.bat` repete os 20 debates com o esforço de raciocínio padrão do `gpt-6-luna` (`medium`) e grava em `resultados-luna-raciocinio/`.

| Coleta | Modelo | Raciocínio | Temperatura |
| --- | --- | --- | --- |
| `resultados/` | `gpt-4o-mini` | não tem | 0,7 |
| `resultados-luna/` | `gpt-6-luna` | desligado | 0,7 |
| `resultados-luna-raciocinio/` | `gpt-6-luna` | `medium` | não enviada |

- **Primeira e segunda:** isolam a troca de modelo.
- **Segunda e terceira:** mudam o raciocínio e a temperatura ao mesmo tempo. Uma diferença entre elas não pode ser atribuída só ao raciocínio.
- **Tokens:** na terceira coleta, `tokens_saida` inclui o raciocínio. O valor separado, por fala, está no JSON, em `tokens_raciocinio_por_fala`. O texto do raciocínio não é registrado.
