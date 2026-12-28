"""Servidor da versão web: entrega a página e gera as falas.

A chave da OpenAI chega no pedido que cria o debate e fica só na memória deste
processo. Ela não é gravada, registrada em log nem devolvida à página, e some
quando o debate termina, é descartado ou o servidor fecha.
"""
import secrets
import threading
import time

import openai
from fastapi import FastAPI, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, SecretStr
from starlette.middleware.trustedhost import TrustedHostMiddleware

from .simulador import MODELOS, RAIZ, Debate, RespostaVazia, nucleo

PROFESSORES = {"luciana", "luigi"}
ESTUDANTES = set(nucleo.PROMPTS_COMPLETOS) - PROFESSORES
VALIDADE = 6 * 3600  # segundos sem uso até um debate ser descartado
MAX_DEBATES = 50

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
# Recusa páginas de outros endereços que tentem falar com o servidor local.
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])

debates = {}  # id -> [debate, último uso]
trava = threading.Lock()


@app.middleware("http")
async def sem_cache_antigo(pedido, seguir):
    # Depois de uma atualização, o navegador não deve usar arquivos velhos.
    resposta = await seguir(pedido)
    resposta.headers["Cache-Control"] = "no-store" if pedido.url.path.startswith("/api/") else "no-cache"
    return resposta


@app.exception_handler(RequestValidationError)
async def pedido_invalido(_pedido, _erro):
    # O erro padrão devolve o conteúdo recebido, o que incluiria a chave.
    return JSONResponse({"detail": "Pedido inválido. Recarregue a página e tente de novo."}, 422)


class NovoDebate(BaseModel):
    chave: SecretStr
    modelo: str
    pauta: str
    turma: list[str] = Field(min_length=5, max_length=5)
    rodadas: int = Field(ge=5, le=10)
    semente: int | None = Field(None, ge=0, lt=2**53)


def descrever_erro(e):
    """Explica o erro sem repetir a mensagem da OpenAI, que pode conter parte da chave."""
    if isinstance(e, RespostaVazia):
        return "O modelo devolveu uma fala vazia."
    if isinstance(e, openai.AuthenticationError):
        return "A OpenAI recusou a chave. Confira se ela foi copiada inteira e se continua ativa."
    if isinstance(e, openai.PermissionDeniedError):
        return "A chave não tem permissão para usar este modelo."
    if isinstance(e, openai.NotFoundError):
        return "Este modelo não está disponível para a sua conta da OpenAI."
    if isinstance(e, openai.RateLimitError):
        if e.code == "insufficient_quota":
            return "A conta da OpenAI está sem crédito ou atingiu o limite de gasto."
        return "O limite de pedidos da conta foi atingido. Espere um pouco."
    if isinstance(e, openai.APITimeoutError):
        return "A OpenAI demorou demais para responder."
    if isinstance(e, openai.APIConnectionError):
        return "Não foi possível conectar à OpenAI. Verifique a internet."
    if isinstance(e, openai.InternalServerError):
        return "A OpenAI está com instabilidade. Espere um pouco."
    return f"Erro inesperado ({type(e).__name__})."


def conferir_chave(debate):
    """Consulta gratuita que detecta chave errada antes de o debate começar."""
    try:
        debate.client.with_options(timeout=20, max_retries=1).models.retrieve(debate.MODEL_NAME)
    except (openai.AuthenticationError, openai.PermissionDeniedError) as e:
        # Chaves restritas podem gerar falas sem poder consultar modelos.
        if isinstance(e, openai.AuthenticationError) and "scope" not in str(e):
            raise


def buscar(id_debate):
    with trava:
        item = debates.get(id_debate)
        if item is None:
            raise HTTPException(410, "Este debate não está mais no servidor, que pode ter sido reiniciado. "
                                     "Encerre para baixar o que já foi dito.")
        item[1] = time.monotonic()
        return item[0]


def guardar(debate):
    id_debate = secrets.token_urlsafe(16)
    limite = time.monotonic() - VALIDADE
    with trava:
        for velho in [k for k, (_, uso) in debates.items() if uso < limite]:
            del debates[velho]
        while len(debates) >= MAX_DEBATES:
            del debates[min(debates, key=lambda k: debates[k][1])]
        debates[id_debate] = [debate, time.monotonic()]
    return id_debate


# As rotas são funções comuns (sem async): o FastAPI as executa em threads, e a
# espera pela OpenAI não trava a página.
@app.post("/api/debates")
def criar(pedido: NovoDebate):
    # Remove espaços, quebras de linha e aspas que às vezes vêm na colagem.
    chave = "".join(pedido.chave.get_secret_value().split()).strip("\"'“”‘’")
    if not chave or not chave.isascii():
        raise HTTPException(400, "A chave colada não parece ser uma chave da OpenAI.")
    turma = pedido.turma
    if (pedido.modelo not in MODELOS or pedido.pauta not in nucleo.PAUTAS_DEBATE
            or turma[0] not in PROFESSORES or len(set(turma)) != 5 or not set(turma[1:]) <= ESTUDANTES):
        raise HTTPException(422, "Pedido inválido. Recarregue a página e tente de novo.")
    semente = pedido.semente if pedido.semente is not None else secrets.randbelow(10**9)
    debate = Debate(chave, pedido.modelo, turma, pedido.pauta, pedido.rodadas, semente)
    try:
        conferir_chave(debate)
    except openai.OpenAIError as e:
        raise HTTPException(502, descrever_erro(e)) from None
    return {"id": guardar(debate), "registro": debate.registro, "proximo": debate.proximo}


@app.post("/api/debates/{id_debate}/falas/{turno}")
def gerar(id_debate: str, turno: int):
    debate = buscar(id_debate)
    try:
        return debate.gerar_fala(turno)
    except IndexError:
        raise HTTPException(409, "A página e o servidor perderam a sincronia. "
                                 "Encerre para baixar o que já foi dito.") from None
    except (openai.OpenAIError, RespostaVazia) as e:
        raise HTTPException(502, descrever_erro(e)) from None


@app.delete("/api/debates/{id_debate}", status_code=204)
def descartar(id_debate: str):
    with trava:
        debates.pop(id_debate, None)
    return Response(status_code=204)


app.mount("/", StaticFiles(directory=RAIZ / "web", html=True))
