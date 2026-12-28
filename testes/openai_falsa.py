"""Imita a API da OpenAI para testes, sem rede e sem custo.

Aplica as regras documentadas que importam aqui: recusa chave errada e recusa
temperatura no gpt-6-luna quando o raciocínio está ligado. Para usar a página
com falas falsas:

    python testes/openai_falsa.py
    OPENAI_BASE_URL=http://127.0.0.1:9100/v1 python -m servidor

Chaves aceitas: sk-teste (normal) e sk-instavel (falha na terceira fala, depois volta).
"""
import sys
import time

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()
app.state.pedidos = []
app.state.instaveis = 0
app.state.espera = 0


def erro(status, codigo, mensagem="mensagem com sk-***ste"):
    return JSONResponse({"error": {"message": mensagem, "type": "erro", "param": None, "code": codigo}}, status)


def chave(pedido):
    return pedido.headers.get("authorization", "").removeprefix("Bearer ")


@app.get("/v1/models/{modelo}")
def modelo(modelo: str, pedido: Request):
    if chave(pedido) == "sk-restrita":
        return erro(403, None, "Missing scopes: api.model.read")
    if chave(pedido) not in ("sk-teste", "sk-instavel"):
        return erro(401, "invalid_api_key")
    return {"id": modelo, "object": "model", "created": 0, "owned_by": "teste"}


@app.post("/v1/chat/completions")
def completar(corpo: dict, pedido: Request):
    if corpo["model"] == "gpt-6-luna" and "temperature" in corpo and corpo.get("reasoning_effort", "medium") != "none":
        return erro(400, "unsupported_parameter")
    if chave(pedido) == "sk-instavel":
        app.state.instaveis += 1
        if 3 <= app.state.instaveis <= 5:  # a biblioteca repete duas vezes sozinha
            return erro(429, "insufficient_quota")
    app.state.pedidos.append(corpo)
    time.sleep(app.state.espera)
    n = len(app.state.pedidos)
    return {
        "id": f"r{n}", "object": "chat.completion", "created": 0, "model": corpo["model"] + "-teste",
        "system_fingerprint": None,
        "choices": [{"index": 0, "finish_reason": "stop", "message": {
            "role": "assistant", "content": f"Fala falsa número {n}, só para teste. Não veio de nenhum modelo.\n\nSegundo parágrafo, com \"aspas\" e <b>marcas</b>."}}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120},
    }


if __name__ == "__main__":
    app.state.espera = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    uvicorn.run(app, port=9100, log_level="warning")
