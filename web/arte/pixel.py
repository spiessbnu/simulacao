"""Ferramentas mínimas para desenhar pixel art por código.

Cada parte do desenho é uma máscara (forma) preenchida com cor chapada; luz e
sombra são outras formas recortadas por ela. Nada é suavizado: cada pixel tem
uma única cor da paleta, o que permite ampliar em múltiplos inteiros.
"""
from PIL import Image, ImageChops, ImageDraw

ESCALA = 8  # as formas são traçadas maiores e reduzidas com limiar de 50%


def curva(pontos, passos=10):
    """Curva fechada de Catmull-Rom que passa pelos pontos dados."""
    n, saida = len(pontos), []
    for i in range(n):
        p0, p1, p2, p3 = (pontos[(i + k) % n] for k in (-1, 0, 1, 2))
        for s in range(passos):
            t = s / passos
            saida.append(tuple(
                0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3)
                for a, b, c, d in zip(p0, p1, p2, p3)))
    return saida


class Tela:
    def __init__(self, largura, altura):
        self.tam = (largura, altura)
        self.img = Image.new("RGBA", self.tam)

    def forma(self, pontos, reta=False):
        w, h = self.tam
        m = Image.new("L", (w * ESCALA, h * ESCALA))
        pts = pontos if reta else curva(pontos)
        ImageDraw.Draw(m).polygon([(x * ESCALA, y * ESCALA) for x, y in pts], fill=255)
        return m.resize(self.tam, Image.BOX).point(lambda v: 255 if v >= 128 else 0)

    def pinta(self, mascara, cor):
        self.img.paste(Image.new("RGBA", self.tam, cor), (0, 0), mascara)

    def parte(self, pontos, cor, contorno=None, tons=(), reta=False):
        """Forma com cor base, tons recortados por ela e contorno interno."""
        m = self.forma(pontos, reta)
        self.pinta(m, cor)
        for pts, tom in tons:
            self.pinta(ImageChops.multiply(m, self.forma(pts)), tom)
        if contorno:
            self.pinta(borda(m), contorno)
        return m

    def px(self, cor, *pontos):
        """Pixels avulsos; (x, y) ou (x, y, largura[, altura])."""
        d = ImageDraw.Draw(self.img)
        for x, y, *r in pontos:
            w, h = (r + [1, 1][len(r):]) if r else (1, 1)
            d.rectangle((x, y, x + w - 1, y + h - 1), fill=cor)

    def mapa(self, x, y, linhas, cores):
        for j, linha in enumerate(linhas):
            for i, c in enumerate(linha):
                if c in cores:
                    self.img.putpixel((x + i, y + j), Image.new("RGBA", (1, 1), cores[c]).getpixel((0, 0)))


def desloca(m, dx, dy):
    s = m.copy()  # a margem da tela não conta como lado de fora
    s.paste(m, (dx, dy))
    return s


def borda(m):
    """Pixels da máscara que encostam no lado de fora."""
    miolo = m
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        miolo = ImageChops.multiply(miolo, desloca(m, *d))
    return ImageChops.subtract(m, miolo)
