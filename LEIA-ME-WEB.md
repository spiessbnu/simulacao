# Versão web da simulação

Debate em sala simulada, no navegador, com falas geradas pela OpenAI. A lógica é a de `debate_core.py`, sem alteração.

## Como usar

No Windows, dê dois cliques em `iniciar.bat`. O primeiro uso instala as bibliotecas e leva um ou dois minutos. A página abre sozinha. Deixe a janela preta aberta durante o uso e feche-a para sair.

Em outros sistemas, com Python 3.10 ou mais recente:

```bash
python -m pip install -r requirements-web.txt
python -m servidor
```

Cole a sua chave da OpenAI na página e clique em **Iniciar debate**. O debate não fica salvo no programa: baixe o texto, o CSV ou o JSON no fim, ou a qualquer momento em **Encerrar** (dá para voltar ao debate depois).

## A chave

Ela sai do campo da página para o programa que roda no seu computador, e dele para a OpenAI. Fica só na memória: não é gravada em arquivo, em log, no navegador nem nas transcrições. O programa só aceita acesso do próprio computador.

## O que foi preservado e o que mudou

Preservados: personas, pautas, abertura atribuída a quem conduz a aula, sorteio de quem fala, memória das seis falas mais recentes, formato do prompt, temperatura 0,7 e número de falas. As limitações conhecidas dessa lógica, como a perda da pauta, também continuam.

Diferenças em relação ao programa em PyGame:

- **Modelo:** `gpt-6-luna` é o padrão, e `gpt-4o-mini` segue disponível até a OpenAI desligá-lo, em 14/1/2027. O modelo novo só aceita temperatura com o raciocínio desligado, então ele é chamado com `reasoning_effort: "none"`. Assim, a temperatura é a mesma nos dois.
- **Erros:** no original, uma falha da OpenAI vira fala de personagem e entra na memória do debate. Aqui o debate pausa, e o botão **Tentar de novo** repete o turno com a mesma pessoa.
- **Semente:** cada debate tem uma, registrada no arquivo baixado. Ela determina quem fala, não o que o modelo escreve. O JSON segue os campos da coleta de referência e acrescenta `origem`, `completo` e `reasoning_effort`.

Trocar de modelo muda as falas. Não misture debates dos dois modelos em uma análise sem registrar isso; o campo `modelo_resposta` informa qual respondeu.

## Para publicar em um servidor

Esta versão é para uso no próprio computador. Para outras pessoas acessarem pela internet, ainda faltariam:

- hospedagem com HTTPS, porque as chaves passariam pela rede;
- liberar o endereço público em `servidor/app.py`, que hoje só aceita acesso local;
- controle de acesso e limite de uso;
- um texto de privacidade: quem administra o servidor teria, em tese, acesso às chaves em uso.

## Desenvolvimento

- `servidor/simulador.py`: ponte com `debate_core.py`. `servidor/app.py`: rotas e tratamento da chave.
- `web/`: página. `web/dados.js` é gerado por `python web/ferramentas/gerar_dados.py`; não edite à mão.
- Testes: `python -m pip install pytest httpx` e `python -m pytest testes`. Eles usam uma OpenAI simulada (`testes/openai_falsa.py`) e conferem o sorteio com os 20 debates reais da coleta.
