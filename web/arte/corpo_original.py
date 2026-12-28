"""Corpo à carteira para os bustos originais, sem alterar o rosto.

O PNG original (64x64) entra inteiro. Só se desenha o que falta abaixo dele:
tronco, braços, carteira e, na fala, a boca aberta. As cores saem da própria
arte e o volume é calculado pela distância à borda, com a luz vindo do alto e
da esquerda e transições em xadrez, como no sombreado original.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw
from pixel import Tela, borda

OX, LARGURA, ALTURA = 13, 94, 112
CAMISA = ["#302160", "#35358f", "#3141a3", "#3852bf", "#3852bf", "#3d61e4"]
PELE = ["#bd4651", "#e26c52", "#f08961", "#faa282", "#fcbe91", "#fcbe91"]
BAYER = np.array([[0, 2], [3, 1]]) / 4 - 0.375


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def distancia(m):
    """Distância de cada pixel da forma ao pixel de fora mais próximo."""
    a = np.pad(np.array(m) > 0, 1)
    fora = np.argwhere(~a)
    d = np.zeros(a.shape)
    for y, x in np.argwhere(a):
        d[y, x] = math.sqrt(((fora - (y, x)) ** 2).sum(1).min())
    return d[1:-1, 1:-1]


def suave(a):
    for _ in range(2):
        p = np.pad(a, 1, mode="edge")
        a = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:] + 2 * a) / 6
    return a


def volume(t, m, rampa, contorno, raio=6, xadrez=0.10):
    d = distancia(m)
    altura = suave(np.sqrt(1 - (1 - np.minimum(d / raio, 1)) ** 2) * raio)
    gy, gx = np.gradient(altura)
    n = np.sqrt(gx**2 + gy**2 + 1)
    luz = (gx * 0.45 + gy * 0.55 + 0.70) / n
    yy, xx = np.indices(d.shape)
    v = (luz - 0.05) / 0.95 + BAYER[yy % 2, xx % 2] * xadrez
    idx = np.clip((v * len(rampa)).astype(int), 0, len(rampa) - 1)
    px = t.img.load()
    for y, x in np.argwhere(np.array(m) > 0):
        px[int(x), int(y)] = rgb(rampa[idx[y, x]])
    if contorno:
        t.pinta(borda(m), contorno)


def uniao(*ms):
    r = ms[0]
    for m in ms[1:]:
        r = ImageChops.lighter(r, m)
    return r


def segmento(t, a, b, la, lb):
    """Dedo ou membro: cápsula de a até b, com larguras la e lb."""
    k = 8
    m = Image.new("L", (LARGURA * k, ALTURA * k))
    d = ImageDraw.Draw(m)
    for i in range(41):
        s = i / 40
        x, y, r = (a[0] + (b[0] - a[0]) * s) * k, (a[1] + (b[1] - a[1]) * s) * k, (la + (lb - la) * s) * k / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    return m.resize(t.tam, Image.BOX).point(lambda v: 255 if v >= 128 else 0)


def monta(original, falando, boca=None):
    t = Tela(LARGURA, ALTURA)
    o = lambda pts: [(x + OX, y) for x, y in pts]
    contorno = "#841908"
    # tronco
    t.parte(o([(17, 62), (51, 62), (50, 90), (18, 90)]), "#3852bf", None, reta=True)
    px = t.img.load()
    for y in range(62, 90):
        for x in range(17, 51):
            if x > 44 + (y % 5 == 0) or (x > 39 and (x + y) % 2):
                px[x + OX, y] = rgb("#3141a3")
            if y > 80 and (y > 82 or (x + y) % 2):
                px[x + OX, y] = rgb("#35358f")
    # carteira
    t.px("#003a8c", (14, 103, 62, 5), (11, 109, 68, 3))
    t.px("#002c6b", (62, 103, 14, 5), (65, 109, 14, 3))
    t.px("#1a1020", (18, 108, 3, 1), (69, 108, 3, 1))
    t.px("#bccbe4", (2, 100, 86, 4), (3, 104, 84, 1))
    t.px("#dfeafc", (3, 85, 84, 15), (2, 87, 86, 13))
    t.px("#f4f8ff", (4, 85, 72, 1))
    t.px("#bccbe4", (78, 86, 8, 1), (83, 87, 4, 13))

    def sombra(m, dy=2):
        s = Image.new("L", m.size)
        s.paste(m, (1, dy))
        for x, y in ((x, y) for y in range(86, 100) for x in range(LARGURA)):
            if s.getpixel((x, y)):
                px[x, y] = rgb("#a9bbdb")

    # braço da direita
    if falando:
        volume(t, segmento(t, (56.5 + OX, 76), (60 + OX, 90), 10, 10), PELE, contorno, 5)
    else:
        ante = t.forma(o([(51, 76), (60, 76), (62, 84), (61, 91), (55, 95), (44, 95), (34, 93), (33, 88), (43, 86), (51, 85)]))
        sombra(ante)
        volume(t, ante, PELE, contorno, 5)
    manga = t.forma(o([(49, 60), (56, 61), (60, 68), (62, 78), (57, 81), (50, 80), (49, 70)]))
    volume(t, manga, CAMISA[:-1], "#302160", 6)
    # braço da esquerda, cruzado à frente
    ante = t.forma(o([(5, 76), (4, 84), (5, 91), (9, 96), (16, 97), (28, 96), (37, 95), (39, 91), (36, 89), (27, 88), (19, 85), (16, 76)]))
    mao = t.forma(o([(35, 88), (40, 86), (46, 87), (50, 90), (50, 94), (46, 97), (40, 97), (35, 95)]))
    braco = uniao(ante, mao)
    sombra(braco)
    volume(t, braco, PELE, contorno, 6)
    for x, y, w in ((44, 90, 5), (43, 92, 6), (43, 94, 6)):
        t.px("#e26c52", (x + OX, y, w, 1))
    manga = t.forma(o([(5.2, 58), (4.2, 64), (3.4, 71), (3.2, 78), (7, 81), (13, 82), (18, 80), (19, 71), (18, 60)]))
    manga.paste(0, (0, 0, LARGURA, 61))  # o ombro é o do original
    volume(t, manga, CAMISA, "#302160", 8)
    # busto original, intacto
    busto = original.copy()
    if falando and boca:
        boca(busto)
    t.img.alpha_composite(busto, (OX, 0))
    if falando:
        cot, pul = (60.5 + OX, 91), (69 + OX, 69)
        base = [(65.4, 58.5), (68.8, 57.6), (72.2, 58.2), (75.2, 60)]
        ponta = [(64.4, 49.2), (68.6, 46.6), (72.9, 47.8), (77.2, 52.2)]
        desl = lambda p: (p[0] + OX, p[1])
        palma = t.forma(o([(63.5, 58), (69, 56), (75, 57.5), (77, 62), (74, 68), (67, 69), (64, 65)]))
        polegar = segmento(t, desl((66.5, 65)), desl((60.6, 57.6)), 5, 3.4)
        dedos = [segmento(t, desl(a), desl(b), 4.3, 3.7) for a, b in zip(base, ponta)]
        antebraco = segmento(t, cot, pul, 11, 7.4)
        tudo = uniao(palma, polegar, antebraco, *dedos)
        volume(t, tudo, PELE, contorno, 5)
        for i in range(3):  # separação entre os dedos
            (ax, ay), (bx, by) = [((p[i][0] + p[i + 1][0]) / 2 + OX, (p[i][1] + p[i + 1][1]) / 2) for p in (base, ponta)]
            for f in np.linspace(0, 1, 30):
                x, y = int(ax + (bx - ax) * f), int(ay + (by - ay) * f)
                if tudo.getpixel((x, y)):
                    px[x, y] = rgb("#e26c52" if f < 0.75 else "#841908")
        for x, y in ((67, 62), (68, 63), (69, 63), (70, 63), (71, 62), (72, 61), (68, 66), (67, 65), (67, 64)):
            px[x + OX, y] = rgb("#f08961")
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
