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

PASTA = Path(__file__).parent.parent / "assets"

OX, LARGURA, ALTURA = 13, 94, 114
# do mais escuro ao mais claro, seguidos do contorno; tirados de cada retrato
UNIFORME = ["#302160", "#35358f", "#3141a3", "#3852bf", "#3852bf", "#3d61e4"], "#302160"
SOCIAL = ["#766eba", "#9b95ef", "#cac6ff", "#e2e0ff", "#e2e0ff", "#fffcfc"], "#412e71"
NEGRA_ESCURA = ["#401317", "#491b1d", "#531f1b", "#5d271b", "#693422", "#693422"], "#2f071a"
CLARA = ["#bd4651", "#e26c52", "#f08961", "#faa282", "#fcbe91", "#fcbe91"]

# pele, ombros (esquerdo, direito) e boca: linha dos lábios e, se os lábios
# são desenhados cheios no retrato, a abertura começa um pixel abaixo
LARGO, ESTREITO = (12.8, 50.0), (13.6, 48.6)
TURMA = {
    "carlos": (NEGRA_ESCURA, LARGO, (35, 42, False)),
    "lucas": ((["#5f1d20", "#732b2c", "#80362d", "#8b3e28", "#974e32", "#974e32"], "#460a24"), LARGO, (35, 42, False)),
    "mateus": ((["#8d2d10", "#9a3a1d", "#a64629", "#b15134", "#c26245", "#c26245"], "#6f1b01"), LARGO, (35, 42, False)),
    "vinicius": ((CLARA, "#93303f"), ESTREITO, (33, 40, False)),
    "juliana": (NEGRA_ESCURA, ESTREITO, (32, 40, True)),
    "mariana": ((["#6b2120", "#8a3e26", "#924428", "#994929", "#a2532c", "#a2532c"], "#42131a"), ESTREITO, (32, 40, True)),
    "sofia": ((CLARA, "#841908"), ESTREITO, (32, 40, True)),
    "luciana": ((["#a03c35", "#cc6049", "#e88152", "#f99a65", "#fab786", "#fab786"], "#6c1f2f"), ESTREITO, (32, 40, True)),
    "luigi": ((["#401801", "#5a2201", "#632501", "#732a00", "#7a3107", "#7a3107"], "#331301"), ESTREITO, (33, 40, False)),
}
PROFESSORES = ("luciana", "luigi")
BAYER = np.array([[0, 2], [3, 1]]) / 4 - 0.375


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


def mistura(a, b, k):
    return tuple(round(x * (1 - k) + y * k) for x, y in zip(rgb(a), rgb(b)))


def tons_da_palma(pele):
    """A palma tem menos pigmento que o dorso, sobretudo em peles escuras."""
    base = rgb(pele[0][4])
    luminancia = (0.30 * base[0] + 0.59 * base[1] + 0.11 * base[2]) / 255
    k = 0.45 * max(0.0, 0.70 - luminancia)
    return ["#%02x%02x%02x" % mistura(c, "#e8a67e", k)[:3] for c in pele[0]]


def pinta_braco(t, partes, pele, camisa, sombra_mesa=True, luz_manga=0.0, palma=False):
    """Converte o modelo em pixels: tons da paleta, contorno e linhas internas."""
    parte, tom, prof, nomes = renderiza(partes, t.tam, (OX, 60))
    (pele, linha_pele), (camisa, linha_camisa) = pele, camisa
    for q, nome in enumerate(nomes):
        if nome == "manga":  # o ombro é o do original
            parte[:62][parte[:62] == q] = -1
    cheio = parte >= 0
    tons_palma = tons_da_palma((pele, linha_pele)) if palma else pele
    px = t.img.load()
    h, w = parte.shape
    if sombra_mesa:
        for y in range(86, 101):
            for x in range(3, 87):
                if not cheio[y, x] and cheio[y - 2, x - 1]:
                    px[x, y] = rgb("#a9bbdb")
    manga = [n.startswith("manga") for n in nomes]
    for y, x in np.argwhere(cheio):
        x, y = int(x), int(y)
        q = parte[y, x]
        e_manga = manga[q]
        rampa = camisa if e_manga else pele if nomes[q] in ("antebraco", "braco", "punho") else tons_palma
        k = (tom[y, x] + 0.35) / 1.25 + (luz_manga - 0.16 if e_manga else 0) + BAYER[y % 2, x % 2] * 0.10
        cor = rampa[int(np.clip(k * len(rampa), 0, len(rampa) - 1))]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if not (0 <= a < w and 0 <= b < h):
                continue
            if not cheio[b, a]:
                if e_manga and b < 62:
                    continue
                cor = linha_camisa if e_manga else linha_pele
                break
            if parte[b, a] != q and manga[parte[b, a]] != e_manga:
                if not e_manga:
                    cor = linha_pele
                break
            salto = prof[b, a] - prof[y, x]
            if salto > 2.5:  # outra parte passa à frente: linha de contorno
                cor = linha_pele if not e_manga else linha_camisa
                break
            if parte[b, a] != q and (dx, dy) in ((1, 0), (0, 1)) and "palma" not in (nomes[q], nomes[parte[b, a]]) and not {"antebraco", "punho", "manga_antebraco"} & {nomes[q], nomes[parte[b, a]]}:
                cor = camisa[1] if e_manga else tons_palma[1]
        px[x, y] = rgb(cor)


def limpa(t, contornos):
    """Apaga pixels de contorno presos ao desenho por um único lado."""
    px = t.img.load()
    escuros = {rgb(c) for c in contornos}
    fundo = {(0, 0, 0, 0), rgb("#dfeafc"), rgb("#a9bbdb"), rgb("#f4f8ff")}
    soltos = [(x, y) for y in range(1, t.tam[1] - 1) for x in range(1, LARGURA - 1)
              if px[x, y] in escuros and sum(px[x + a, y + b] in fundo for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) == 3
              and any(px[x + a, y + b] in escuros for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for x, y in soltos:
        px[x, y] = next(px[x + a, y + b] for a, b in ((0, 1), (1, 0), (-1, 0), (0, -1)) if px[x + a, y + b] in fundo)


def abre_boca(im, pele, x0, x1, labios_cheios):
    """Mesmo desenho para todos: linha, dentes, interior e lábio inferior."""
    tons, contorno = pele
    d = ImageDraw.Draw(im)
    y = 40 if labios_cheios else 39
    x0 += 1 if labios_cheios else 0
    d.rectangle((x0, y + 1 if not labios_cheios else 40, x1, 43), fill=tons[4])
    d.line((x0, y, x1, y), fill=contorno)
    d.line((x0 + 1, y + 1, x1 - 1, y + 1), fill=mistura("#f7e6e2", tons[4], 0.22))
    d.point([(x0, y + 1), (x1, y + 1)], fill=tons[0])
    d.line((x0 + 1, y + 2, x1 - 1, y + 2), fill=contorno)
    d.line((x0 + 2, y + 3, x1 - 2, y + 3), fill=tons[0] if labios_cheios else tons[1])
    d.point([(x0 + 1, y + 3), (x1 - 1, y + 3)], fill=tons[2])


def carteira(t):
    t.px("#003a8c", (14, 105, 62, 5), (11, 111, 68, 3))
    t.px("#002c6b", (62, 105, 14, 5), (65, 111, 14, 3))
    t.px("#1a1020", (18, 110, 3, 1), (69, 110, 3, 1))
    t.px("#bccbe4", (2, 102, 86, 4), (3, 106, 84, 1))
    t.px("#dfeafc", (3, 85, 84, 17), (2, 87, 86, 15))
    t.px("#f4f8ff", (4, 85, 72, 1))
    t.px("#bccbe4", (78, 86, 8, 1), (83, 87, 4, 15))


def retrato(nome):
    return Image.open(PASTA / f"{nome}.png").convert("RGBA").resize((64, 64), Image.NEAREST)


def monta(nome, falando):
    """Estudantes ficam à carteira; professores, em pé e cortados na cintura."""
    pele, (ex, dx), boca = TURMA[nome]
    prof = nome in PROFESSORES
    camisa = SOCIAL if prof else UNIFORME
    t = Tela(LARGURA, 92 if prof else ALTURA)
    px = t.img.load()
    # tronco, com sombra à direita e, no caso dos estudantes, junto à carteira
    t.parte([(x + OX, y) for x, y in [(12, 60), (52, 60), (50, 92), (12, 92)]], camisa[0][3], None, reta=True)
    for y in range(62, 92):
        for x in range(12, 52):
            if x > 45 or (x > 40 and (x + y) % 2):
                px[x + OX, y] = rgb(camisa[0][2])
            if not prof and y > 80 and (y > 82 or (x + y) % 2):
                px[x + OX, y] = rgb(camisa[0][1])
    if prof:  # abotoamento, na continuação do retrato
        t.px(camisa[0][1], (32 + OX, 62, 1, 30))
        t.px(camisa[0][5], (33 + OX, 62, 3, 30))
        t.px(camisa[0][0], *[(34 + OX, y) for y in (68, 78, 88)])
    else:
        carteira(t)
    esq, dir_ = v(ex, -1, 0), v(dx, -1, 0)  # ombros
    mesa = -20.0
    baixo = v(0, -1, 0)
    aberta = dict(flexao=[(2, 6, 5), (4, 9, 6), (7, 12, 8), (8, 14, 10)], abertura=7, polegar=(40, 25, 4, 4))
    pinta = lambda partes, luz=0.0, palma=False: pinta_braco(t, partes, pele, camisa, not prof, luz, palma)
    # braço da direita
    if falando:
        cot = v(dx + 14, -23, 18) if prof else v(dx + 9.4, mesa, 25)
        cot = dir_ + (cot - dir_) / np.linalg.norm(cot - dir_) * 35
        rumo = v(0.24, 1, 0.12) if prof else v(0.30, 1, 0.12)
        pul = cot + rumo / np.linalg.norm(rumo) * 30
        partes = braco(dir_, cot, pul, prof) | mao(pul, v(0.10, 1, 0.05), v(-0.12, 0, 1), v(-1, 0, 0.1), **aberta)
    elif prof:  # braço solto ao lado do corpo
        cot = dir_ + v(4.5, -34.5, 3) / np.linalg.norm(v(4.5, -34.5, 3)) * 35
        partes = braco(dir_, cot, cot + v(-1, -29, 8), prof)
    else:  # a mão fica encoberta pelo outro braço, por isso não é desenhada
        pul = v(31, mesa + 0.5, 37)
        partes = braco(dir_, alcanca(dir_, pul, v(1.6, -0.6, -0.3)), pul)
    pinta(partes, -0.12, falando)
    # braço da esquerda
    if prof:
        cot = esq + v(-4.5, -34.5, 3) / np.linalg.norm(v(4.5, -34.5, 3)) * 35
        partes = braco(esq, cot, cot + v(1, -29, 8), prof)
    else:
        pul = v(19.5, mesa + (1 if falando else 3.5), 44)
        partes = braco(esq, alcanca(esq, pul, v(-1, -0.6, -0.3)), pul)
        partes |= mao(pul, v(1, -0.04, 0.02), v(0, -0.75, -0.66), v(0, 1, -1), [(12, 12, 6), (12, 13, 6), (13, 14, 6), (14, 14, 6)], abertura=2, polegar=(24, 5, 5, 5))
    pinta(partes)
    for y in range(63, 85):  # contorno do tronco onde o braço se afasta
        for x in (12 + OX, 51 + OX, 50 + OX):
            if px[x, y][3] and px[x, y][:3] in {rgb(c)[:3] for c in camisa[0][1:4]} and not (px[x - 1, y][3] and px[x + 1, y][3]):
                px[x, y] = rgb(camisa[1])
    if not prof:
        limpa(t, (pele[1], camisa[1]))
    busto = retrato(nome)
    if falando:
        abre_boca(busto, pele, *boca)
    t.img.alpha_composite(busto, (OX, 0))
    return t.img


if __name__ == "__main__":
    for nome in TURMA:
        for estado in ("ouvindo", "falando"):
            monta(nome, estado == "falando").save(PASTA / f"{nome}-{estado}.png")
