"""Corpo à carteira para os bustos originais, sem alterar o rosto.

O PNG original (64x64) entra inteiro. Só se desenha o que falta abaixo dele:
tronco, braços (modelo 3D em anatomia.py), carteira e, na fala, a boca aberta.
As cores saem da própria arte, com transições em xadrez como no original.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from anatomia import alcanca, braco, gira, mao, renderiza, v
from pixel import Tela

OX, LARGURA, ALTURA = 13, 94, 114
CAMISA = ["#302160", "#35358f", "#3141a3", "#3852bf", "#3852bf", "#3d61e4"]
PELE = ["#bd4651", "#e26c52", "#f08961", "#faa282", "#fcbe91", "#fcbe91"]
BAYER = np.array([[0, 2], [3, 1]]) / 4 - 0.375


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def pinta_braco(t, partes, sombra_mesa=True, luz_manga=0.0):
    """Converte o modelo em pixels: tons da paleta, contorno e linhas internas."""
    parte, tom, prof, nomes = renderiza(partes, t.tam, (OX, 60))
    for q, nome in enumerate(nomes):
        if nome == "manga":  # o ombro é o do original
            parte[:62][parte[:62] == q] = -1
    cheio = parte >= 0
    px = t.img.load()
    h, w = parte.shape
    if sombra_mesa:
        for y in range(86, 101):
            for x in range(3, 87):
                if not cheio[y, x] and cheio[y - 2, x - 1]:
                    px[x, y] = rgb("#a9bbdb")
    manga = [nomes[q] == "manga" if q >= 0 else False for q in range(len(nomes))]
    for y, x in np.argwhere(cheio):
        x, y = int(x), int(y)
        q = parte[y, x]
        e_manga = manga[q]
        rampa = CAMISA if e_manga else PELE
        k = (tom[y, x] + 0.35) / 1.25 + (luz_manga - 0.16 if e_manga else 0) + BAYER[y % 2, x % 2] * 0.10
        cor = rampa[int(np.clip(k * len(rampa), 0, len(rampa) - 1))]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if not (0 <= a < w and 0 <= b < h):
                continue
            if not cheio[b, a]:
                if e_manga and b < 62:
                    continue
                cor = "#302160" if e_manga else "#841908"
                break
            if parte[b, a] != q and manga[parte[b, a]] != e_manga:
                if not e_manga:
                    cor = "#841908"
                break
            salto = prof[b, a] - prof[y, x]
            if salto > 2.5:  # outra parte passa à frente: linha de contorno
                cor = "#841908" if not e_manga else "#302160"
                break
            if parte[b, a] != q and (dx, dy) in ((1, 0), (0, 1)) and "palma" not in (nomes[q], nomes[parte[b, a]]) and "antebraco" not in (nomes[q], nomes[parte[b, a]]):
                cor = "#e26c52"
        px[x, y] = rgb(cor)


def limpa(t):
    """Apaga pixels de contorno presos ao desenho por um único lado."""
    px = t.img.load()
    escuros = {rgb("#302160"), rgb("#841908")}
    fundo = {(0, 0, 0, 0), rgb("#dfeafc"), rgb("#a9bbdb"), rgb("#f4f8ff")}
    soltos = [(x, y) for y in range(1, ALTURA - 1) for x in range(1, LARGURA - 1)
              if px[x, y] in escuros and sum(px[x + a, y + b] in fundo for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) == 3
              and any(px[x + a, y + b] in escuros for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in soltos:
        px[x, y] = next(px[x + a, y + b] for a, b in ((0, 1), (1, 0), (-1, 0), (0, -1)) if px[x + a, y + b] in fundo)


def monta(original, falando, boca=None):
    t = Tela(LARGURA, ALTURA)
    px = t.img.load()
    # tronco
    t.parte([(x + OX, y) for x, y in [(12, 60), (52, 60), (50, 92), (12, 92)]], "#3852bf", None, reta=True)
    for y in range(62, 92):
        for x in range(12, 52):
            if x > 45 or (x > 40 and (x + y) % 2):
                px[x + OX, y] = rgb("#3141a3")
            if y > 80 and (y > 82 or (x + y) % 2):
                px[x + OX, y] = rgb("#35358f")
    # carteira
    t.px("#003a8c", (14, 105, 62, 5), (11, 111, 68, 3))
    t.px("#002c6b", (62, 105, 14, 5), (65, 111, 14, 3))
    t.px("#1a1020", (18, 110, 3, 1), (69, 110, 3, 1))
    t.px("#bccbe4", (2, 102, 86, 4), (3, 106, 84, 1))
    t.px("#dfeafc", (3, 85, 84, 17), (2, 87, 86, 15))
    t.px("#f4f8ff", (4, 85, 72, 1))
    t.px("#bccbe4", (78, 86, 8, 1), (83, 87, 4, 15))

    esq, dir_ = v(13.6, -1, 0), v(48.6, -1, 0)  # ombros
    mesa = -20.0
    baixo = v(0, -1, 0)
    # braço da direita
    if falando:
        cot = v(58, mesa, 25)
        cot = dir_ + (cot - dir_) / np.linalg.norm(cot - dir_) * 35
        rumo = v(0.30, 1, 0.12)
        pul = cot + rumo / np.linalg.norm(rumo) * 30
        partes = braco(dir_, cot, pul)
        partes |= mao(pul, v(0.10, 1, 0.05), v(-0.12, 0, 1), v(-1, 0, 0.1), [(2, 6, 5), (4, 9, 6), (7, 12, 8), (8, 14, 10)], abertura=7, polegar=(40, 25, 4, 4))
    else:
        # a mão fica encoberta pelo outro braço, por isso não é desenhada
        pul = v(31, mesa + 0.5, 37)
        cot = alcanca(dir_, pul, v(1.6, -0.6, -0.3))
        partes = braco(dir_, cot, pul)
    pinta_braco(t, partes, luz_manga=-0.12)
    # braço da esquerda, com a mão pousada sobre a outra
    pul = v(19.5, mesa + (1 if falando else 3.5), 44)
    cot = alcanca(esq, pul, v(-1, -0.6, -0.3))
    partes = braco(esq, cot, pul)
    partes |= mao(pul, v(1, -0.04, 0.02), v(0, -0.75, -0.66), v(0, 1, -1), [(12, 12, 6), (12, 13, 6), (13, 14, 6), (14, 14, 6)], abertura=2, polegar=(24, 5, 5, 5))
    pinta_braco(t, partes)
    limpa(t)
    busto = original.copy()
    if falando and boca:
        boca(busto)
    t.img.alpha_composite(busto, (OX, 0))
    return t.img


def boca_sofia(im):
    d = ImageDraw.Draw(im)
    d.rectangle((33, 40, 40, 43), fill="#fcbe91")
    d.line((33, 40, 40, 40), fill="#73183b")
    d.line((34, 41, 39, 41), fill="#f7e6e2")
    d.point([(33, 41), (40, 41)], fill="#a23048")
    d.line((34, 42, 39, 42), fill="#73183b")
    d.line((35, 43, 38, 43), fill="#d95a5a")
    d.point([(34, 43), (39, 43)], fill="#f08961")


if __name__ == "__main__":
    aqui = Path(__file__).parent
    sofia = Image.open(aqui.parent / "assets" / "sofia.png").convert("RGBA").resize((64, 64), Image.NEAREST)
    for estado in ("ouvindo", "falando"):
        monta(sofia, estado == "falando", boca_sofia).save(aqui / "propostas" / f"sofia-e-{estado}.png")
