# -*- coding: utf-8 -*-
"""Terceira coleta: gpt-6-luna com o esforço de raciocínio padrão ("medium").

Reaproveita coletar.py: mesmas pautas, turma, rodadas, repetições, memória,
prompts e sementes. Cada debate tem a mesma ordem de falantes dos seus pares no
gpt-4o-mini e no gpt-6-luna sem raciocínio.

A temperatura não é enviada, porque o gpt-6-luna não a aceita com o raciocínio
ligado. Portanto, em relação à segunda coleta mudam duas coisas ao mesmo tempo:
o raciocínio e a temperatura.

O esforço é enviado de forma explícita, embora seja o padrão, para que a coleta
continue reproduzível se a OpenAI mudar o padrão.

Os resultados vão para resultados-luna-raciocinio/. As outras pastas de
resultados não são alteradas.
"""
import json
import random
import sys

import openai

import coletar

MODELO = "gpt-6-luna"
RACIOCINIO = "medium"
RESULTADOS_ORIGINAIS = coletar.PASTA / "resultados"

coletar.SAIDA = coletar.PASTA / "resultados-luna-raciocinio"


class SimuladorLunaRaciocinio(coletar.SimuladorRegistrado):
    # Um valor por fala gerada no debate em curso; None se a API não informar.
    tokens_raciocinio = []

    def __init__(self, *args):
        super().__init__(*args)
        self.MODEL_NAME = MODELO
        # O raciocínio pode demorar mais que o limite de 60 s da primeira coleta.
        self.client = self.client.with_options(timeout=300)
        SimuladorLunaRaciocinio.tokens_raciocinio = []

    def gerar_resposta(self, mensagens):
        # Ver coletar.py: preserva o sorteio de falantes se houver nova tentativa.
        estado = random.getstate()
        try:
            r = self.client.chat.completions.create(
                model=self.MODEL_NAME, messages=mensagens,
                reasoning_effort=RACIOCINIO,
            )
        finally:
            random.setstate(estado)
        texto = r.choices[0].message.content
        if not texto:
            raise RuntimeError("O modelo devolveu uma fala vazia.")
        detalhes = r.usage.completion_tokens_details
        SimuladorLunaRaciocinio.tokens_raciocinio.append(
            detalhes.reasoning_tokens if detalhes else None
        )
        self.ultima_chamada = {
            "modelo_resposta": r.model,
            "system_fingerprint": r.system_fingerprint,
            "finish_reason": r.choices[0].finish_reason,
            "tokens_entrada": r.usage.prompt_tokens,
            # Inclui os tokens de raciocínio, que são cobrados como saída.
            "tokens_saida": r.usage.completion_tokens,
        }
        return texto


gerar_debate_original = coletar.gerar_debate
descrever_erro_original = coletar.descrever_erro


def gerar_debate(chave, id_debate, *args):
    debate = gerar_debate_original(chave, id_debate, *args)
    por_fala = SimuladorLunaRaciocinio.tokens_raciocinio
    debate["temperatura"] = None  # Não enviada; vale o comportamento do modelo.
    debate["reasoning_effort"] = RACIOCINIO
    debate["tokens_raciocinio"] = sum(t or 0 for t in por_fala)
    debate["tokens_raciocinio_por_fala"] = por_fala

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


coletar.SimuladorRegistrado = SimuladorLunaRaciocinio
coletar.gerar_debate = gerar_debate
coletar.descrever_erro = descrever_erro


if __name__ == "__main__":
    print(f"Modelo: {MODELO}, com raciocínio no esforço padrão ({RACIOCINIO}).")
    sys.exit(coletar.main())
