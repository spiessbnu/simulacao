"""Abre a versão web neste computador: python -m servidor"""
import mimetypes
import socket
import sys
import webbrowser

import uvicorn

from .app import app


def reservar_porta():
    """Usa a 8000 ou a próxima livre. Só este computador consegue acessar."""
    for porta in range(8000, 8050):
        s = socket.socket()
        try:
            s.bind(("127.0.0.1", porta))
            s.listen(128)
            return s, porta
        except OSError:
            s.close()
    sys.exit("Nenhuma porta livre entre 8000 e 8049.")


def main():
    # Em alguns Windows o registro associa .js a texto, e o navegador o recusa.
    mimetypes.add_type("text/javascript", ".js")
    mimetypes.add_type("text/css", ".css")
    s, porta = reservar_porta()
    endereco = f"http://127.0.0.1:{porta}"
    print(f"\n  Simulação aberta em {endereco}\n"
          "  Deixe esta janela aberta durante o uso. Para sair, feche-a.\n", flush=True)
    if "--sem-navegador" not in sys.argv:
        webbrowser.open(endereco)
    uvicorn.Server(uvicorn.Config(app, log_level="warning")).run(sockets=[s])


if __name__ == "__main__":
    main()
