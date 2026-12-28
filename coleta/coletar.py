# -*- coding: utf-8 -*-
"""Coleta de debates de referência com o gpt-4o-mini.

Desenho: 4 pautas x 5 repetições = 20 debates de 25 falas geradas (5 rodadas),
sempre com a turma do Quadro 3 do artigo.

A lógica vem de debate_core.py, sem alteração: personas, pautas, sorteio de
falantes, memória de seis falas, formato do prompt e temperatura. Só o
tratamento de erros difere: na interface original, uma falha da API vira fala
de um personagem; aqui, o debate é descartado e refeito na próxima execução.

A chave da API é lida de OPENAI_API_KEY ou pedida em um campo oculto. Ela não é
gravada nem exibida.
"""
import csv
import getpass
import hashlib
import json
import os
import random
import sys
import types
import warnings
from datetime import datetime, timezone
from pathlib import Path

import openai

PASTA = Path(__file__).resolve().parent
SAIDA = PASTA / "resultados"

TURMA = ["luciana", "vinicius", "lucas", "mariana", "sofia"]
RODADAS = 5
REPETICOES = 5
SEMENTE_BASE = 20261228


def importar_nucleo():
    """Importa debate_core.py sem exigir PyGame, usado apenas na interface."""
    for nome in ("pygame", "pyperclip"):
        sys.modules.setdefault(nome, types.ModuleType(nome))
    for pasta in (PASTA, PASTA.parent):
        arquivo = pasta / "debate_core.py"
        if arquivo.exists():
            sys.path.insert(0, str(pasta))
            import debate_core
            # Normaliza quebras de linha para o hash ser igual em Windows e Linux.
            conteudo = arquivo.read_bytes().replace(b"\r\n", b"\n")
            return debate_core, hashlib.sha256(conteudo).hexdigest()
    sys.exit("debate_core.py não foi encontrado ao lado deste script.")


nucleo, HASH_NUCLEO = importar_nucleo()


class SimuladorRegistrado(nucleo.DebateSimulator):
    """Mesma lógica do original; registra metadados e não esconde erros."""

    def __init__(self, chave, *args):
        super().__init__(chave, *args)
        # Refaz a mesma requisição em falhas passageiras de rede ou de limite.
        self.client = openai.OpenAI(api_key=chave, max_retries=5, timeout=60)
        self.ultima_chamada = None

    def gerar_resposta(self, mensagens):
        # Ao repetir uma requisição, a biblioteca da OpenAI usa o mesmo gerador
        # aleatório do sorteio de falantes. Restaurar o estado preserva a semente.
        estado = random.getstate()
        try:
            r = self.client.chat.completions.create(
                model=self.MODEL_NAME, messages=mensagens, temperature=0.7
            )
        finally:
            random.setstate(estado)
        texto = r.choices[0].message.content
        if not texto:
            raise RuntimeError("O modelo devolveu uma fala vazia.")
        self.ultima_chamada = {
            "modelo_resposta": r.model,
            "system_fingerprint": r.system_fingerprint,
            "finish_reason": r.choices[0].finish_reason,
            "tokens_entrada": r.usage.prompt_tokens,
            "tokens_saida": r.usage.completion_tokens,
        }
        return texto


def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def gerar_debate(chave, id_debate, pauta, repeticao, semente):
    # A semente fixa o sorteio de falantes. O texto do modelo continua variável.
    random.seed(semente)
    texto_pauta = nucleo.PAUTAS_DEBATE[pauta]
    sim = SimuladorRegistrado(chave, TURMA, TURMA, texto_pauta)
    inicio = agora()
    falas = [{"turno": 0, "falante": TURMA[0], "texto": texto_pauta, "gerada": False}]
    total = RODADAS * len(TURMA)
    for turno in range(1, total + 1):
        pauta_na_memoria = len(sim.historico) <= sim.MAX_HISTORICO
        fala = sim.proximo_turno()
        falas.append({
            "turno": turno, "falante": fala["speaker"], "texto": fala["text"],
            "gerada": True, "pauta_na_memoria": pauta_na_memoria,
            **sim.ultima_chamada,
        })
        print(f"\r  fala {turno}/{total}", end="", flush=True)
    print()
    return {
        "id": id_debate, "pauta": pauta, "repeticao": repeticao, "semente": semente,
        "modelo_solicitado": sim.MODEL_NAME, "temperatura": 0.7,
        "memoria_falas": sim.MAX_HISTORICO, "rodadas": RODADAS, "turma": TURMA,
        "personas": {n: nucleo.PROMPTS_COMPLETOS[n] for n in TURMA},
        "sha256_debate_core": HASH_NUCLEO, "versao_openai": openai.__version__,
        "inicio_utc": inicio, "fim_utc": agora(), "falas": falas,
    }


def gravar(caminho, texto, encoding="utf-8"):
    """Grava em arquivo temporário e renomeia, para nunca deixar arquivo parcial."""
    temporario = caminho.with_name(caminho.name + ".tmp")
    with open(temporario, "w", encoding=encoding, newline="") as f:
        f.write(texto)
    os.replace(temporario, caminho)


def salvar_debate(debate):
    linhas = [f"{debate['pauta']} (repetição {debate['repeticao']})", ""]
    for f in debate["falas"]:
        linhas += [f"[{f['turno']}] {f['falante'].capitalize()}: {f['texto']}", ""]
    gravar(SAIDA / f"{debate['id']}.txt", "\n".join(linhas))
    # O JSON vem por último: a existência dele marca o debate como completo.
    gravar(SAIDA / f"{debate['id']}.json", json.dumps(debate, ensure_ascii=False, indent=2))


def consolidar():
    """Reúne todos os debates completos em um CSV, uma linha por fala."""
    campos = ["debate", "pauta", "repeticao", "semente", "turno", "falante", "gerada",
              "pauta_na_memoria", "modelo_resposta", "system_fingerprint",
              "finish_reason", "tokens_entrada", "tokens_saida", "texto"]
    entrada = saida = 0
    caminho = SAIDA / "falas.csv"
    # utf-8-sig faz o Excel reconhecer os acentos.
    with open(caminho, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, campos)
        w.writeheader()
        for arquivo in sorted(SAIDA.glob("debate_*.json")):
            d = json.loads(arquivo.read_text(encoding="utf-8"))
            for fala in d["falas"]:
                w.writerow({"debate": d["id"], "pauta": d["pauta"],
                            "repeticao": d["repeticao"], "semente": d["semente"], **fala})
                entrada += fala.get("tokens_entrada", 0)
                saida += fala.get("tokens_saida", 0)
    return entrada, saida


def ler_chave():
    chave = os.getenv("OPENAI_API_KEY", "").strip()
    if chave:
        print("Usando a chave da variável de ambiente OPENAI_API_KEY.")
        return chave
    with warnings.catch_warnings():
        # Se o terminal não consegue ocultar a digitação, é melhor parar.
        warnings.simplefilter("error", getpass.GetPassWarning)
        try:
            chave = getpass.getpass("Cole a chave da OpenAI e tecle Enter (ela não aparece): ")
        except getpass.GetPassWarning:
            sys.exit("Este terminal não oculta a chave. Rode pelo Prompt de Comando ou PowerShell.")
    return chave.strip() or sys.exit("Nenhuma chave informada.")


def descrever_erro(e):
    # A mensagem original da OpenAI pode conter parte da chave; não a exibimos.
    if isinstance(e, openai.AuthenticationError):
        return "a OpenAI recusou a chave. Confira se ela foi copiada inteira."
    if isinstance(e, openai.PermissionDeniedError):
        return "a chave não tem permissão para usar este modelo."
    if isinstance(e, openai.NotFoundError):
        return "o modelo não está disponível para esta conta."
    if isinstance(e, openai.RateLimitError):
        if e.code == "insufficient_quota":
            return "a conta está sem crédito ou atingiu o limite de gasto."
        return "limite de requisições atingido. Espere alguns minutos."
    if isinstance(e, openai.APIConnectionError):
        return "não foi possível conectar à OpenAI. Verifique a internet."
    return f"erro inesperado ({type(e).__name__})."


def main():
    SAIDA.mkdir(exist_ok=True)
    # Uma repetição de cada pauta por vez: se a coleta parar, fica equilibrada.
    plano = []
    for rep in range(1, REPETICOES + 1):
        for i, pauta in enumerate(nucleo.PAUTAS_DEBATE, 1):
            plano.append((f"debate_p{i}_r{rep}", pauta, rep, SEMENTE_BASE + 100 * i + rep))
    pendentes = [p for p in plano if not (SAIDA / f"{p[0]}.json").exists()]
    print(f"{len(plano) - len(pendentes)} de {len(plano)} debates prontos.")

    if pendentes:
        chave = ler_chave()
        for id_debate, pauta, rep, semente in pendentes:
            print(f"{id_debate}: {pauta}")
            try:
                salvar_debate(gerar_debate(chave, id_debate, pauta, rep, semente))
            except KeyboardInterrupt:
                print("\nColeta interrompida. Rode de novo para continuar.")
                break
            except (openai.OpenAIError, RuntimeError) as e:
                motivo = str(e) if isinstance(e, RuntimeError) else descrever_erro(e)
                print(f"\nColeta interrompida: {motivo}")
                print("Os debates prontos estão salvos. Rode de novo para continuar.")
                break

    entrada, saida = consolidar()
    prontos = sum((SAIDA / f"{p[0]}.json").exists() for p in plano)
    print(f"\n{prontos} de {len(plano)} debates em {SAIDA}")
    print(f"Tokens registrados: {entrada} de entrada e {saida} de saída.")
    return 0 if prontos == len(plano) else 1


if __name__ == "__main__":
    sys.exit(main())
