"""Testes da versão web. Uso: python -m pytest testes"""
import ast
import json
import random
import socket
import sys
import threading
import time
from pathlib import Path

import openai
import pytest
import uvicorn
from fastapi.testclient import TestClient

RAIZ = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RAIZ), str(RAIZ / "testes")]

import openai_falsa  # noqa: E402
from servidor import simulador  # noqa: E402
from servidor.app import app, debates  # noqa: E402

TURMA = ["luciana", "vinicius", "lucas", "mariana", "sofia"]
PAUTAS = list(simulador.nucleo.PAUTAS_DEBATE)
COLETA = json.loads((RAIZ / "testes" / "coleta_falantes.json").read_text())


@pytest.fixture(scope="session")
def endereco():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    s.listen()
    servidor = uvicorn.Server(uvicorn.Config(openai_falsa.app, log_level="warning"))
    threading.Thread(target=servidor.run, kwargs={"sockets": [s]}, daemon=True).start()
    while not servidor.started:
        time.sleep(0.02)
    return f"http://127.0.0.1:{s.getsockname()[1]}/v1"


@pytest.fixture
def web(endereco, monkeypatch):
    monkeypatch.setenv("OPENAI_BASE_URL", endereco)
    openai_falsa.app.state.pedidos.clear()
    openai_falsa.app.state.instaveis = 0
    debates.clear()
    return TestClient(app, base_url="http://127.0.0.1:8000")


def criar(web, **troca):
    return web.post("/api/debates", json={
        "chave": "sk-teste", "modelo": "gpt-6-luna", "pauta": PAUTAS[0], "turma": TURMA,
        "rodadas": 5, "semente": 7, **troca})


def gerar_tudo(web, id_debate, total=25):
    return [web.post(f"/api/debates/{id_debate}/falas/{t}").json() for t in range(1, total + 1)]


@pytest.mark.parametrize("nome", COLETA)
def test_sorteio_repete_a_coleta_real(web, nome):
    """Com a mesma semente, quem fala é igual ao da coleta com a OpenAI."""
    r = criar(web, semente=COLETA[nome]["semente"], pauta=PAUTAS[int(nome[8]) - 1]).json()
    assert [f["fala"]["falante"] for f in gerar_tudo(web, r["id"])] == COLETA[nome]["falantes"]


@pytest.mark.parametrize("modelo", simulador.MODELOS)
def test_pedidos_iguais_aos_do_programa_original(web, monkeypatch, endereco, modelo):
    gerar_tudo(web, criar(web, modelo=modelo).json()["id"])
    novos = list(openai_falsa.app.state.pedidos)
    openai_falsa.app.state.pedidos.clear()

    monkeypatch.setattr(simulador.nucleo, "random", random)
    random.seed(7)
    original = simulador.nucleo.DebateSimulator(
        "sk-teste", TURMA, TURMA, simulador.nucleo.PAUTAS_DEBATE[PAUTAS[0]])
    for _ in range(25):
        original.proximo_turno()
    extras = {"model": modelo, **simulador.MODELOS[modelo]}
    assert novos == [{**p, **extras} for p in openai_falsa.app.state.pedidos]


def test_proximo_anunciado_e_quem_fala(web):
    r = criar(web).json()
    anunciado = r["proximo"]
    for f in gerar_tudo(web, r["id"]):
        assert f["fala"]["falante"] == anunciado
        anunciado = f["proximo"]
    assert anunciado is None


def test_debates_simultaneos_nao_interferem(web):
    a, b = (criar(web, semente=7).json()["id"] for _ in range(2))
    pares = [[web.post(f"/api/debates/{i}/falas/{t}").json()["fala"]["falante"] for i in (a, b)] for t in range(1, 26)]
    assert all(x == y for x, y in pares)


def test_erro_nao_vira_fala_e_pode_repetir(web):
    r = criar(web, chave="sk-instavel").json()
    url = f"/api/debates/{r['id']}/falas/"
    web.post(url + "1")
    esperado = web.post(url + "2").json()["proximo"]
    falha = web.post(url + "3")
    assert falha.status_code == 502 and "sem crédito" in falha.json()["detail"]
    assert "sk-" not in falha.text
    assert web.post(url + "3").json()["fala"]["falante"] == esperado
    assert len(debates[r["id"]][0].historico) == 4


def test_pedido_repetido_nao_gera_de_novo(web):
    url = f"/api/debates/{criar(web).json()['id']}/falas/1"
    assert web.post(url).json() == web.post(url).json()
    assert len(openai_falsa.app.state.pedidos) == 1


def test_turno_fora_de_ordem(web):
    assert web.post(f"/api/debates/{criar(web).json()['id']}/falas/3").status_code == 409


def test_chave_errada_barrada_antes_do_debate(web):
    r = criar(web, chave="sk-errada")
    assert r.status_code == 502 and "recusou a chave" in r.json()["detail"] and "sk-" not in r.text


def test_chave_com_sobras_da_colagem_e_chave_restrita(web):
    assert criar(web, chave=' "sk-teste"\n').status_code == 200
    assert criar(web, chave="sk-restrita").status_code == 200


def test_chave_nunca_volta_nem_vai_para_o_log(web, capfd, caplog):
    r = criar(web, chave="sk-teste")
    invalido = criar(web, chave="sk-teste", rodadas=99)
    respostas = [r.text, invalido.text] + [json.dumps(f) for f in gerar_tudo(web, r.json()["id"])]
    assert invalido.status_code == 422
    assert not any("sk-teste" in t for t in respostas + [caplog.text, *capfd.readouterr()])


def test_descartar(web):
    id_debate = criar(web).json()["id"]
    assert web.delete(f"/api/debates/{id_debate}").status_code == 204
    assert web.post(f"/api/debates/{id_debate}/falas/1").status_code == 410


def test_recusa_outro_endereco(web):
    assert web.get("/", headers={"host": "exemplo.com"}).status_code == 400


def test_dados_da_pagina_em_dia_com_o_nucleo():
    texto = (RAIZ / "web" / "dados.js").read_text(encoding="utf-8")
    personagens, pautas = (ast.literal_eval(p.split(" = ", 1)[1].rsplit(";", 1)[0])
                           for p in texto.split("const ")[1:])
    assert {n: {"persona": p["persona"], "iniciativa": p["iniciativa"]} for n, p in personagens.items()} \
        == simulador.nucleo.PROMPTS_COMPLETOS
    assert {p["titulo"]: p["texto"] for p in pautas} == simulador.nucleo.PAUTAS_DEBATE


def test_versao_da_biblioteca():
    assert f"openai=={openai.__version__}" in (RAIZ / "requirements-web.txt").read_text()
