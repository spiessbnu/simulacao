"""Ponte entre debate_core.py e a versão web.

Toda a lógica do debate continua em debate_core.py, usado sem alteração:
personas, pautas, sorteio de quem fala, memória de seis falas, formato do
prompt e temperatura. Este módulo só acrescenta o que uma página precisa:
escolha do modelo, erros que não viram fala, sorteio separado por debate e
registro dos metadados de cada chamada.
"""
import hashlib
import random
import sys
import threading
import types
from datetime import datetime, timezone
from pathlib import Path

import openai

RAIZ = Path(__file__).resolve().parents[1]

# debate_core.py importa PyGame e pyperclip no topo, mas só os usa na interface
# antiga. Módulos vazios evitam instalá-los aqui.
for _nome in ("pygame", "pyperclip"):
    sys.modules.setdefault(_nome, types.ModuleType(_nome))
sys.path.insert(0, str(RAIZ))
import debate_core as nucleo  # noqa: E402

# Quebras de linha normalizadas: o hash é o mesmo no Windows e no Linux, e
# comparável ao registrado na coleta de referência.
HASH_NUCLEO = hashlib.sha256(
    Path(nucleo.__file__).read_bytes().replace(b"\r\n", b"\n")
).hexdigest()

TEMPERATURA = 0.7

# Parâmetros além dos originais, por modelo. O gpt-6-luna só aceita temperatura
# com o raciocínio desligado (o padrão dele é "medium"). Com "none", os dois
# modelos respondem direto e com a mesma temperatura, o que mantém a comparação.
# https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md
MODELOS = {
    "gpt-6-luna": {"reasoning_effort": "none"},
    "gpt-4o-mini": {},
}


class _SorteioPorDebate:
    """Substitui o `random` global que debate_core.py enxerga.

    Cada debate tem o próprio gerador, com a própria semente. Assim, dois
    debates abertos ao mesmo tempo não interferem um no outro, nem a biblioteca
    da OpenAI, que usa o `random` global ao repetir requisições. A sequência é a
    mesma de `random.seed(semente)` no programa original.
    """

    def __init__(self):
        self._local = threading.local()

    def usar(self, gerador):
        self._local.gerador = gerador

    def __getattr__(self, nome):
        return getattr(self._local.gerador, nome)


_sorteio = nucleo.random = _SorteioPorDebate()


def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class RespostaVazia(Exception):
    """O modelo respondeu sem texto."""


class Debate(nucleo.DebateSimulator):
    def __init__(self, chave, modelo, turma, pauta, rodadas, semente):
        super().__init__(chave, turma, turma, nucleo.PAUTAS_DEBATE[pauta])
        self.client = openai.OpenAI(api_key=chave, max_retries=2, timeout=60)
        self.MODEL_NAME = modelo
        self.total = rodadas * len(turma)
        self.falas = []
        self.trava = threading.Lock()
        self._gerador = random.Random(semente)
        self._sorteado = None
        self._chamada = None
        self.registro = {
            "pauta": pauta, "semente": semente, "modelo_solicitado": modelo,
            "temperatura": TEMPERATURA, **{"reasoning_effort": None, **MODELOS[modelo]},
            "memoria_falas": self.MAX_HISTORICO, "rodadas": rodadas, "turma": turma,
            "personas": {n: nucleo.PROMPTS_COMPLETOS[n] for n in turma},
            "sha256_debate_core": HASH_NUCLEO, "versao_openai": openai.__version__,
            "inicio_utc": agora(),
        }

    def escolher_proximo_falante(self):
        # O sorteio original, feito uma vez por turno: a página mostra quem se
        # prepara antes de a fala chegar, e repetir após um erro não sorteia
        # outra pessoa.
        if self._sorteado is None:
            _sorteio.usar(self._gerador)
            self._sorteado = super().escolher_proximo_falante()
        return self._sorteado

    @property
    def proximo(self):
        return self.escolher_proximo_falante() if len(self.falas) < self.total else None

    def gerar_resposta(self, mensagens):
        # No original, uma falha da API vira fala de personagem e entra na
        # memória do debate. Aqui o erro sobe, e o turno pode ser repetido.
        r = self.client.chat.completions.create(
            model=self.MODEL_NAME, messages=mensagens, temperature=TEMPERATURA,
            **MODELOS[self.MODEL_NAME],
        )
        texto = r.choices[0].message.content
        if not texto or not texto.strip():
            raise RespostaVazia
        self._chamada = {
            "modelo_resposta": r.model,
            "system_fingerprint": r.system_fingerprint,
            "finish_reason": r.choices[0].finish_reason,
            "tokens_entrada": r.usage.prompt_tokens if r.usage else None,
            "tokens_saida": r.usage.completion_tokens if r.usage else None,
        }
        return texto

    def gerar_fala(self, turno):
        """Devolve a fala do turno (de 1 a `total`), gerando-a se for a seguinte."""
        with self.trava:
            if turno == len(self.falas) + 1 <= self.total:
                _sorteio.usar(self._gerador)
                pauta_na_memoria = len(self.historico) <= self.MAX_HISTORICO
                dados = self.proximo_turno()
                self._sorteado = None
                self.falas.append({
                    "turno": turno, "falante": dados["speaker"], "texto": dados["text"],
                    "gerada": True, "pauta_na_memoria": pauta_na_memoria, **self._chamada,
                    "gerada_em_utc": agora(),
                })
                if turno == self.total:
                    self.client = None  # a chave não é mais necessária
            elif not 1 <= turno <= len(self.falas):
                raise IndexError(turno)
            # Um pedido repetido devolve a fala já gerada, sem nova cobrança.
            proximo = self.proximo if turno == len(self.falas) else self.falas[turno]["falante"]
            return {"fala": self.falas[turno - 1], "proximo": proximo}
