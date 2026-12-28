# -*- coding: utf-8 -*-
"""Repete a coleta de referência com o gpt-6-luna, para comparação pareada.

Reaproveita coletar.py: mesmas pautas, turma, rodadas, repetições, memória,
prompts, temperatura e sementes. Assim, cada debate tem a mesma ordem de
falantes do seu par no gpt-4o-mini, e só o modelo muda.

Única diferença na chamada: reasoning_effort="none". O gpt-6-luna raciocina por
padrão (nível "medium") e só aceita temperatura com o raciocínio desligado. O
gpt-4o-mini não tem essa etapa, então desligá-la também aproxima as condições.

Os resultados vão para resultados-luna/. A pasta resultados/, com a coleta
original, é apenas lida, para conferir a ordem dos falantes.
"""
import json
import random
import sys

import openai

import coletar

MODELO = "gpt-6-luna"
RACIOCINIO = "none"
RESULTADOS_ORIGINAIS = coletar.PASTA / "resultados"

coletar.SAIDA = coletar.PASTA / "resultados-luna"


class SimuladorLuna(coletar.SimuladorRegistrado):
    # Soma do debate em curso; deve ficar em zero com o raciocínio desligado.
    tokens_raciocinio = 0

    def __init__(self, *args):
        super().__init__(*args)
        self.MODEL_NAME = MODELO
        SimuladorLuna.tokens_raciocinio = 0

    def gerar_resposta(self, mensagens):
        # Ver coletar.py: preserva o sorteio de falantes se houver nova tentativa.
        estado = random.getstate()
        try:
            r = self.client.chat.completions.create(
                model=self.MODEL_NAME, messages=mensagens, temperature=0.7,
                reasoning_effort=RACIOCINIO,
            )
        finally:
            random.setstate(estado)
        texto = r.choices[0].message.content
        if not texto:
            raise RuntimeError("O modelo devolveu uma fala vazia.")
        detalhes = r.usage.completion_tokens_details
        SimuladorLuna.tokens_raciocinio += (detalhes and detalhes.reasoning_tokens) or 0
        self.ultima_chamada = {
            "modelo_resposta": r.model,
            "system_fingerprint": r.system_fingerprint,
            "finish_reason": r.choices[0].finish_reason,
            "tokens_entrada": r.usage.prompt_tokens,
            "tokens_saida": r.usage.completion_tokens,
        }
        return texto


gerar_debate_original = coletar.gerar_debate
descrever_erro_original = coletar.descrever_erro


def gerar_debate(chave, id_debate, *args):
    debate = gerar_debate_original(chave, id_debate, *args)
    debate["reasoning_effort"] = RACIOCINIO
    debate["tokens_raciocinio"] = SimuladorLuna.tokens_raciocinio

    # Confere o pareamento com a coleta original, quando ela está na pasta.
    par = RESULTADOS_ORIGINAIS / f"{id_debate}.json"
    debate["ordem_igual_ao_par"] = None
    if par.exists():
        original = json.loads(par.read_text(encoding="utf-8"))
        ordem = [f["falante"] for f in debate["falas"]]
        if ordem != [f["falante"] for f in original["falas"]]:
            raise RuntimeError(f"a ordem dos falantes difere da coleta original em {id_debate}.")
        debate["ordem_igual_ao_par"] = True
    return debate


def descrever_erro(e):
    if isinstance(e, openai.BadRequestError):
        return f"a OpenAI recusou um parâmetro da chamada ({e.param or e.code or 'não informado'})."
    return descrever_erro_original(e)


coletar.SimuladorRegistrado = SimuladorLuna
coletar.gerar_debate = gerar_debate
coletar.descrever_erro = descrever_erro


if __name__ == "__main__":
    print(f"Modelo: {MODELO}, com raciocínio desligado e temperatura 0,7.")
    sys.exit(coletar.main())
