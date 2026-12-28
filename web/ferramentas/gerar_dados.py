"""Gera web/dados.js a partir de debate_core.py e menu.py.

As personas, as pautas e as descrições curtas têm uma única fonte: o código em
Python. O script lê os dicionários com `ast`, sem importar os módulos, para não
depender de PyGame. Rode de novo sempre que os textos mudarem:

    python web/ferramentas/gerar_dados.py
"""
import ast
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def ler_constantes(arquivo, nomes):
    """Devolve as constantes de nível de módulo pedidas em `nomes`."""
    arvore = ast.parse((RAIZ / arquivo).read_text(encoding="utf-8"))
    valores = {}
    for no in arvore.body:
        if isinstance(no, ast.Assign) and getattr(no.targets[0], "id", None) in nomes:
            valores[no.targets[0].id] = ast.literal_eval(no.value)
    faltando = set(nomes) - set(valores)
    if faltando:
        raise SystemExit(f"Não encontrei em {arquivo}: {', '.join(sorted(faltando))}")
    return valores


def main():
    core = ler_constantes("debate_core.py", ["PROMPTS_COMPLETOS", "PAUTAS_DEBATE"])
    menu = ler_constantes("menu.py", ["professores", "alunos", "personalidades"])

    personagens = {
        nome: {
            "nome": nome.capitalize(),
            "papel": papel,
            "curto": menu["personalidades"][nome]["curto"],
            "persona": core["PROMPTS_COMPLETOS"][nome]["persona"],
            "iniciativa": core["PROMPTS_COMPLETOS"][nome]["iniciativa"],
        }
        for papel, nomes in (("professor", menu["professores"]), ("estudante", menu["alunos"]))
        for nome in nomes
    }
    pautas = [{"titulo": t, "texto": x} for t, x in core["PAUTAS_DEBATE"].items()]

    saida = RAIZ / "web" / "dados.js"
    saida.write_text(
        "// Arquivo gerado por web/ferramentas/gerar_dados.py. Não edite à mão.\n"
        f"const PERSONAGENS = {json.dumps(personagens, ensure_ascii=False, indent=2)};\n"
        f"const PAUTAS = {json.dumps(pautas, ensure_ascii=False, indent=2)};\n",
        encoding="utf-8",
    )
    print(f"{saida.relative_to(RAIZ)}: {len(personagens)} personagens, {len(pautas)} pautas")


if __name__ == "__main__":
    main()
