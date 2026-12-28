"""Braço e mão em 3D, com proporções humanas, convertidos em pixel art.

O braço é um esqueleto (ombro, cotovelo, punho e as falanges) revestido por
cápsulas de raio variável. Como os ossos têm comprimento fixo, o encurtamento
da pose sai da projeção, e não do olho de quem desenha.

Unidade: 1 pixel do desenho, perto de 0,75 cm. Eixos: x para a direita, y para
cima, z na direção de quem olha. A câmera é ortográfica e olha 20 graus para baixo.
"""
import math

import numpy as np

INCLINACAO = math.radians(20)
C, S = math.cos(INCLINACAO), math.sin(INCLINACAO)
BRACO, ANTEBRACO = 35.0, 30.0
LUZ = np.array([-0.45, 0.70, 0.55]) / np.linalg.norm([-0.45, 0.70, 0.55])

# deslocamento lateral e comprimento do metacarpo; falanges; raio na base
DEDOS = {
    "indicador": (3.7, 11.0, (5.4, 3.3, 2.5), 1.95),
    "medio": (1.25, 11.4, (6.0, 3.8, 2.6), 2.0),
    "anelar": (-1.2, 10.7, (5.5, 3.5, 2.6), 1.9),
    "minimo": (-3.5, 9.6, (4.3, 2.6, 2.3), 1.7),
}


def v(*a):
    return np.array(a, float)


def un(a):
    return a / np.linalg.norm(a)


def gira(a, eixo, graus):
    t, e = math.radians(graus), un(eixo)
    return a * math.cos(t) + np.cross(e, a) * math.sin(t) + e * (e @ a) * (1 - math.cos(t))


def alcanca(ombro, punho, lado):
    """Cotovelo que respeita os dois comprimentos, dobrado para `lado`."""
    d = punho - ombro
    dist = min(np.linalg.norm(d), BRACO + ANTEBRACO - 0.1)
    d = un(d)
    a = (BRACO**2 - ANTEBRACO**2 + dist**2) / (2 * dist)
    h = math.sqrt(max(BRACO**2 - a**2, 0))
    return ombro + d * a + un(lado - d * (lado @ d)) * h


def mao(punho, direcao, palma, polegar_dir, flexao, abertura=0, polegar=(40, 20, 15, 10)):
    """Devolve {parte: [(a, b, ra, rb)]}. `palma` é a normal da palma."""
    d = un(direcao)
    n = un(palma - d * (palma @ d))
    l = np.cross(d, n)
    l = l if l @ polegar_dir > 0 else -l
    partes = {"palma": []}
    for i, (nome, (lat, meta, fal, r)) in enumerate(DEDOS.items()):
        base = punho + l * lat * 0.55 + d * 1.5
        mcp = punho + l * lat + d * meta
        partes["palma"].append((base, mcp, 2.2, r + 0.35))
        eixo = np.cross(d, n)
        flex = flexao[i] if isinstance(flexao[i], tuple) else (flexao[i],) * 3
        rumo = gira(d, np.cross(d, l), abertura * lat / 3.6)
        p, ossos = mcp, []
        for k, (osso, ang) in enumerate(zip(fal, flex)):
            rumo = gira(rumo, eixo, ang)
            q = p + rumo * osso
            ossos.append((p, q, r - 0.13 * k, r - 0.13 * (k + 1)))
            p = q
        partes[nome] = ossos
    # polegar: sai da base da palma, com a eminência tenar
    afasta, frente, f1, f2 = polegar
    p = punho + l * 2.6 + d * 2.2 + n * 0.6
    rumo = un(d * math.cos(math.radians(afasta)) + l * math.sin(math.radians(afasta)) + n * math.sin(math.radians(frente)))
    eixo = np.cross(rumo, d) if afasta > 5 else np.cross(d, n)
    ossos = []
    for osso, ang, ra, rb in ((6.4, 0, 2.9, 2.4), (4.7, f1, 2.3, 2.05), (3.4, f2, 2.05, 1.7)):
        rumo = gira(rumo, eixo, ang)
        q = p + rumo * osso
        ossos.append((p, q, ra, rb))
        p = q
    partes["polegar"] = ossos
    return partes


def braco(ombro, cotovelo, punho, manga_longa=False):
    """Antebraço com o volume do músculo perto do cotovelo e punho fino."""
    u, f = cotovelo - ombro, punho - cotovelo
    if manga_longa:  # o cotovelo e o antebraço ficam dentro do tecido
        return {
            "manga": [(ombro, ombro + u * 0.3, 7.6, 7.6), (ombro + u * 0.3, cotovelo, 7.6, 6.0)],
            "manga_antebraco": [(cotovelo, cotovelo + f * 0.3, 6.0, 6.0), (cotovelo + f * 0.3, cotovelo + f * 0.9, 6.0, 4.6)],
            "punho": [(cotovelo + f * 0.85, punho, 3.4, 3.0)],
        }
    return {
        "antebraco": [(cotovelo, cotovelo + f * 0.28, 4.3, 5.1), (cotovelo + f * 0.28, cotovelo + f * 0.65, 5.1, 4.0),
                      (cotovelo + f * 0.65, punho, 4.0, 3.1), (punho, punho + un(f) * 1.5, 3.1, 3.0)],
        "braco": [(ombro + u * 0.1, ombro + u * 0.55, 6.2, 5.6), (ombro + u * 0.55, cotovelo, 5.6, 4.4)],
        "manga": [(ombro, ombro + u * 0.25, 7.6, 7.9), (ombro + u * 0.25, ombro + u * 0.60, 7.9, 7.3)],
    }


def dist_seg(p, a, b, ra, rb):
    ab = b - a
    t = np.clip((p - a) @ ab / (ab @ ab), 0, 1)
    return np.linalg.norm(p - a - t[:, None] * ab, axis=1) - (ra + (rb - ra) * t)


def campo(p, partes):
    """Distância à superfície e índice da parte mais próxima."""
    d = np.full(len(p), 1e9)
    quem = np.zeros(len(p), int)
    nomes = [n for n, _ in partes]
    for i, (nome, ossos) in enumerate(partes):
        e = np.full(len(p), 1e9)
        k = 1.2 if nome in ("palma", "antebraco", "braco", "manga", "manga_antebraco") else 0.35
        for o in ossos:
            f = dist_seg(p, *o)
            h = np.maximum(k - np.abs(e - f), 0) / k
            e = np.minimum(e, f) - h * h * k / 4
        if nome == "manga" and "antebraco" in nomes or nome == "manga_antebraco":  # barra reta
            a, b = ossos[0][0], ossos[-1][1]
            e = np.maximum(e, (p - b) @ un(b - a))
        troca = e < d
        quem[troca] = i
        # funde a pele entre partes vizinhas, menos a manga
        if nome.startswith("manga") and "antebraco" in nomes or nome == "punho":
            d = np.minimum(d, e)
        else:
            k = 0.8
            h = np.maximum(k - np.abs(d - e), 0) / k
            d = np.minimum(d, e) - h * h * k / 4
    return d, quem


def projeta(p, origem):
    return origem[0] + p[0], origem[1] - p[1] * C + p[2] * S


def renderiza(partes, tam, origem, sub=3):
    """Raios por subpixel. Devolve, por pixel: cobertura, parte, luz e profundidade."""
    partes = list(partes.items())
    w, h = tam
    pts = np.array([projeta(q, origem) for _, os in partes for o in os for q in o[:2]])
    x0, y0 = np.maximum(np.floor(pts.min(0) - 10).astype(int), 0)
    x1, y1 = np.minimum(np.ceil(pts.max(0) + 10).astype(int), (w, h))
    gx, gy = np.meshgrid(np.arange(x0, x1, 1 / sub) + 0.5 / sub, np.arange(y0, y1, 1 / sub) + 0.5 / sub)
    sx, sy = gx.ravel() - origem[0], gy.ravel() - origem[1]
    frente = np.array([0, S, C])
    ini = np.stack([sx, -sy * C, sy * S], 1) + frente * 90
    t = np.zeros(len(ini))
    vivo = np.arange(len(ini))
    acerto = np.zeros(len(ini), bool)
    for _ in range(70):
        d, _q = campo(ini[vivo] - frente * t[vivo, None], partes)
        t[vivo] += np.maximum(d, 0.02) * 0.95
        ok = d < 0.05
        acerto[vivo[ok]] = True
        vivo = vivo[~ok & (t[vivo] < 180)]
        if not len(vivo):
            break
    idx = np.flatnonzero(acerto)
    p = ini[idx] - frente * t[idx, None]
    _, quem = campo(p, partes)
    e = 0.4
    n = np.stack([campo(p + np.eye(3)[k] * e, partes)[0] - campo(p - np.eye(3)[k] * e, partes)[0] for k in range(3)], 1)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    luz = n @ LUZ
    forma = gx.shape
    A = np.full(len(ini), -1); A[idx] = quem
    L = np.zeros(len(ini)); L[idx] = luz
    Z = np.full(len(ini), -1e9); Z[idx] = -t[idx]
    A, L, Z = (m.reshape(forma) for m in (A, L, Z))
    parte = np.full((h, w), -1); tom = np.zeros((h, w)); prof = np.full((h, w), -1e9)
    for y in range(y0, y1):
        for x in range(x0, x1):
            bl = (slice((y - y0) * sub, (y - y0 + 1) * sub), slice((x - x0) * sub, (x - x0 + 1) * sub))
            a = A[bl].ravel()
            if (a >= 0).sum() * 2 >= sub * sub:
                q = np.bincount(a[a >= 0]).argmax()
                parte[y, x], tom[y, x], prof[y, x] = q, L[bl].ravel()[a == q].mean(), Z[bl].ravel()[a == q].mean()
    return parte, tom, prof, [nome for nome, _ in partes]
