"""Sofia nas propostas de estilo A, B, C e D (A + C)."""
from pathlib import Path
from pixel import Tela

PELE, PELE_LUZ, PELE_SOMBRA, PELE_ESCURA = "#f6b58c", "#ffd2ad", "#dd8465", "#a34a3f"
CAB, CAB_LUZ, CAB_SOMBRA, CAB_ESCURA = "#d98a35", "#f7bd62", "#a95a1c", "#5b2a14"
AZUL, AZUL_LUZ, AZUL_SOMBRA, AZUL_ESCURO = "#2f5fc4", "#4f86e6", "#1f4096", "#14245c"
OURO, OURO_SOMBRA = "#f8bb1f", "#b87412"
ARO, ARO_LUZ, LENTE = "#c22a33", "#ea5a55", "#ffeade"
BOCA, LABIO, BRANCO, IRIS, TINTA = "#6d1a2b", "#c4525a", "#fffaf0", "#6b3a1c", "#33140f"


def rabo_de_cavalo(t):
    t.parte([(23, 8), (15, 8), (9, 15), (7, 25), (9, 34), (13, 40), (11, 46), (6, 49), (12, 52), (18, 48), (20, 41), (18, 33), (19, 24), (24, 17)],
            CAB, CAB_ESCURA, [
                ([(22, 13), (17, 20), (16, 30), (18, 40), (15, 51), (24, 48), (24, 14)], CAB_SOMBRA),
                ([(17, 9), (11, 16), (9, 25), (11, 33), (13, 32), (12, 24), (14, 16), (19, 11)], CAB_LUZ),
                ([(14, 39), (13, 45), (9, 49), (13, 49), (16, 45), (16, 40)], CAB_LUZ)])


def retrato(falando):
    """A: retrato 64x64 em três quartos."""
    t = Tela(64, 64)
    rabo_de_cavalo(t)
    # pescoço
    t.parte([(27, 38), (43, 40), (42, 58), (26, 58)], PELE, PELE_ESCURA,
            [([(25, 40), (34, 49), (44, 46), (44, 38), (25, 36)], PELE_SOMBRA)], reta=True)
    # camiseta do uniforme
    t.parte([(26, 50), (17, 52), (9, 56), (5, 62), (3, 74), (62, 74), (60, 62), (56, 56), (49, 52), (43, 50), (39, 58), (34, 59)], AZUL, AZUL_ESCURO, [
        ([(46, 52), (45, 60), (49, 66), (64, 66), (60, 54)], AZUL_SOMBRA),
        ([(23, 53), (14, 55), (8, 61), (10, 65), (15, 59), (25, 55)], AZUL_LUZ)])
    t.px(AZUL_SOMBRA, (14, 60, 1, 4), (15, 59, 1, 2), (50, 60, 1, 4))
    gola(t)
    cabeca(t, "falando" if falando else "ouvindo")
    return t.img


def gola(t):
    for i, (x, y) in enumerate([(25, 50), (26, 51), (27, 52), (28, 53), (29, 54), (30, 55), (31, 56), (32, 56), (33, 57), (34, 57), (35, 57), (36, 56), (37, 56), (38, 55), (39, 54), (40, 53), (41, 52), (42, 51), (43, 50)]):
        t.px(OURO, (x, y, 1, 2))
        t.px(OURO_SOMBRA, (x, y + 2))
        t.px(PELE_ESCURA, (x, y - 1))


def cabeca(t, estado):
    """Rosto do retrato; o estado muda olhar e boca."""
    # orelha
    t.parte([(20, 27), (18, 30), (20, 35), (24, 37), (25, 28)], PELE, PELE_ESCURA)
    t.px(PELE_SOMBRA, (21, 30, 1, 4), (22, 32, 1, 2))
    t.px(OURO, (20, 36, 2, 2))
    # rosto
    t.parte([(23, 15), (23, 28), (25, 38), (30, 44), (36, 47), (41, 46), (46, 40), (49, 31), (48, 20), (42, 13), (30, 11)], PELE, PELE_ESCURA, [
        ([(23, 32), (26, 38), (31, 43), (37, 45), (42, 44), (48, 37), (52, 48), (36, 54), (22, 44)], PELE_SOMBRA),
        ([(34, 16), (30, 21), (32, 24), (42, 24), (45, 20)], PELE_LUZ),
        ([(28, 35), (28, 38), (32, 39), (34, 36), (31, 34)], PELE_LUZ)])
    # cabelo preso, com franja lateral
    t.parte([(25, 6), (19, 13), (19, 22), (20, 28), (24, 29), (26, 22), (32, 17), (39, 15), (43, 19), (47, 27), (51, 31), (55, 30), (52, 26), (52, 18), (47, 9), (37, 4)],
            CAB, CAB_ESCURA, [
                ([(18, 18), (19, 30), (25, 30), (27, 22), (33, 17), (40, 15), (38, 12), (28, 15), (23, 21)], CAB_SOMBRA),
                ([(42, 16), (46, 25), (52, 33), (55, 32), (50, 26), (48, 19)], CAB_SOMBRA),
                ([(30, 7), (27, 11), (34, 10), (42, 11), (48, 18), (49, 15), (44, 8), (37, 6)], CAB_LUZ)])
    t.px(CAB_SOMBRA, (30, 9, 6, 1), (36, 8, 4, 1), (43, 12, 1, 1), (44, 13, 1, 2), (45, 15, 1, 2))
    t.px(CAB_ESCURA, (24, 14, 1, 3), (25, 12, 1, 2), (26, 10, 1, 2), (27, 9, 2, 1))
    # elástico
    t.parte([(21, 6), (19, 11), (21, 15), (25, 13), (25, 7)], OURO, OURO_SOMBRA)
    # sobrancelhas, olhos e óculos
    t.px(CAB_ESCURA, (28, 23, 6, 1), (27, 24, 2, 1), (41, 23, 4, 1), (45, 24, 1, 1))
    for x, w in ((27, 9), (39, 8)):
        t.px(ARO, (x + 1, 26, w - 2, 7), (x, 27, w, 5))
        t.px(LENTE, (x + 1, 27, w - 2, 5))
        t.px(PELE_SOMBRA, (x + 1, 27, w - 2, 1))
        o = x + (3 if w == 9 else 2)
        t.px(TINTA, (o - 1, 27, 5, 1))
        t.px(BRANCO, (o - 1, 28, 5, 3))
        if estado == "pensando":  # olhar para cima e para o lado
            t.px(IRIS, (o + 2, 28, 2, 2))
            t.px(TINTA, (o + 2, 28, 2, 1))
        else:
            t.px(IRIS, (o + 1, 28, 2, 4))
            t.px(TINTA, (o + 1, 29, 2, 2))
            t.px(BRANCO, (o + 1, 28))
        t.px(ARO_LUZ, (x + 2, 26, 3, 1))
    t.px(ARO, (36, 28, 3, 1), (24, 28, 3, 1))
    # nariz e boca
    t.px(PELE_LUZ, (38, 31, 1, 3))
    t.px(PELE_SOMBRA, (39, 33, 1, 2), (36, 35, 1, 1))
    t.px(PELE_ESCURA, (37, 36, 3, 1))
    t.px("#ee9676", (27, 35, 4, 2), (43, 35, 3, 2))
    if estado == "falando":
        t.mapa(32, 38, [
            "bbbbbbbbbbb",
            ".bwwwwwwwb.",
            ".bbbbbbbbb.",
            "..bblllbb..",
            "...bbbbb..."], {"b": BOCA, "w": BRANCO, "l": LABIO})
    elif estado == "pensando":
        t.px(BOCA, (35, 39, 6, 1), (41, 38))
        t.px(LABIO, (36, 40, 4, 1))
    else:
        t.mapa(32, 38, [
            "b.........b",
            ".bb.....bb.",
            "..lbbbbbl..",
            "....lll...."], {"b": BOCA, "l": LABIO})


def retrato_na_carteira(estado):
    """D: rosto do retrato, no mesmo tamanho, com o corpo à carteira (80x96)."""
    t = Tela(80, 96)

    def camada(desenha, *args, dx=3, dy=0):
        c = Tela(64, 64)
        desenha(c, *args)
        t.img.alpha_composite(c.img, (dx, dy))

    sobe = 0 if estado == "falando" else 1
    # encosto da cadeira
    t.parte([(21, 57), (59, 57), (59, 78), (21, 78)], "#1f4096", AZUL_ESCURO, reta=True)
    camada(rabo_de_cavalo, dy=sobe)
    # pescoço e tronco
    t.parte([(30, 38), (46, 40), (45, 60), (29, 60)], PELE, PELE_ESCURA,
            [([(28, 40), (37, 50), (47, 47), (47, 38), (28, 36)], PELE_SOMBRA)], reta=True)
    t.parte([(29, 51), (22, 53), (18, 58), (19, 80), (59, 80), (60, 58), (55, 53), (46, 51), (42, 59), (37, 60)], AZUL, AZUL_ESCURO, [
        ([(50, 51), (49, 62), (47, 84), (66, 84), (66, 52)], AZUL_SOMBRA),
        ([(27, 53), (22, 56), (21, 62), (24, 62), (28, 57)], AZUL_LUZ)])
    camada(gola, dy=1)
    camada(cabeca, estado, dy=sobe)
    # carteira: mesmo desenho da original, com tampo claro e base azul
    t.px("#003a8c", (17, 86, 46, 5), (14, 93, 52, 3))
    t.px("#002c6b", (52, 86, 11, 5), (55, 93, 11, 3))
    t.px(TINTA, (21, 91, 3, 2), (56, 91, 3, 2))
    t.px("#8fa3c4", (2, 72, 76, 14), (1, 74, 78, 10))
    t.px("#dfeafc", (2, 70, 76, 13), (1, 72, 78, 9))
    t.px("#ffffff", (3, 70, 66, 1))
    t.px("#bccbe4", (70, 71, 7, 1), (74, 72, 4, 9))
    # caderno
    t.px("#c9b98a", (29, 81, 23, 1))
    t.px(BRANCO, (29, 73, 23, 8))
    t.px("#9db4d8", (31, 75, 7, 1), (31, 77, 7, 1), (42, 75, 7, 1), (42, 77, 6, 1), (40, 73, 1, 8))
    # braço da esquerda, apoiado
    t.parte([(15, 72), (15, 77), (20, 80), (31, 80), (36, 78), (35, 74), (30, 73), (22, 72)], PELE, PELE_ESCURA, [
        ([(14, 78), (38, 78), (38, 84), (14, 84)], PELE_SOMBRA),
        ([(18, 73), (18, 75), (28, 76), (29, 74)], PELE_LUZ)])
    t.px(PELE_ESCURA, (32, 76, 3, 1))
    t.parte([(23, 54), (18, 57), (14, 65), (13, 74), (18, 77), (23, 75), (25, 67), (27, 59)], AZUL, AZUL_ESCURO, [
        ([(20, 57), (15, 66), (15, 72), (18, 72), (19, 65), (23, 58)], AZUL_LUZ),
        ([(25, 60), (22, 70), (20, 79), (28, 76), (28, 60)], AZUL_SOMBRA)])
    if estado == "falando":  # antebraço erguido, palma aberta
        t.parte([(62, 70), (70, 70), (72, 58), (71, 46), (65, 46), (64, 56)], PELE, PELE_ESCURA, [
            ([(69, 44), (69, 58), (66, 72), (76, 72), (76, 44)], PELE_SOMBRA)])
        t.parte([(54, 54), (59, 56), (66, 63), (74, 66), (73, 73), (65, 75), (57, 72), (52, 64)], AZUL_SOMBRA, AZUL_ESCURO, [
            ([(56, 55), (62, 61), (70, 66), (68, 69), (60, 65), (54, 59)], AZUL)])
        t.mapa(60, 29, [
            ".....kk.kk....",
            "...kkpskpskk..",
            "..kpkpskpskpk.",
            "..kpkpskpskpk.",
            "..kpkpskpskpk.",
            "..kpkpskpskpk.",
            "..kpspsspsspk.",
            "kkkpssssssssk.",
            "kpkpsssssssdk.",
            "kpspssssdssdk.",
            ".kpssssdsssdk.",
            "..kpssssssdk..",
            "...kpssssdk...",
            "....kpsssdk...",
            "....kpsssdk...",
            "....kpsssdk...",
            "....kpsssdk...",
            "....kpsssdk...",
            "....kpsssdk..."], {"k": PELE_ESCURA, "s": PELE, "p": PELE_LUZ, "d": PELE_SOMBRA})
    elif estado == "pensando":  # cotovelo na carteira, mão no queixo
        t.parte([(55, 54), (60, 57), (66, 65), (68, 74), (65, 79), (58, 78), (55, 68), (52, 60)], AZUL_SOMBRA, AZUL_ESCURO, [
            ([(54, 56), (58, 58), (62, 67), (60, 73), (55, 66)], AZUL)])
        t.parte([(56, 80), (62, 80), (64, 75), (60, 65), (56, 53), (48, 53), (51, 66), (54, 75)], PELE, PELE_ESCURA, [
            ([(55, 52), (57, 64), (60, 74), (59, 82), (68, 82), (66, 62), (60, 52)], PELE_SOMBRA)])
        t.parte([(44, 44), (42, 48), (44, 53), (51, 55), (57, 52), (56, 46), (51, 43)], PELE, PELE_ESCURA, [
            ([(43, 51), (58, 50), (58, 57), (43, 57)], PELE_SOMBRA)])
        t.px(PELE_ESCURA, (45, 47, 5, 1), (45, 50, 5, 1))
    else:
        t.parte([(65, 72), (65, 77), (60, 80), (49, 80), (44, 78), (45, 74), (50, 73), (58, 72)], PELE, PELE_ESCURA, [
            ([(42, 78), (67, 78), (67, 84), (42, 84)], PELE_SOMBRA)])
        t.px(PELE_ESCURA, (46, 76, 3, 1))
        t.parte([(55, 54), (60, 57), (65, 65), (67, 74), (62, 77), (57, 75), (55, 67), (52, 59)], AZUL_SOMBRA, AZUL_ESCURO, [
            ([(54, 56), (58, 58), (61, 66), (60, 74), (55, 64)], AZUL)])
    return t.img


def bloco(falando):
    """B: ícone 32x32 de frente, poucas cores e pixels grandes."""
    t = Tela(32, 32)
    topo = [
        "......kkk.......................",
        ".....khhhkk..kkkkkkkk...........",
        "....khhhhhokkhhhhhhhhkk.........",
        "...khhhcckoohhhhhhhhhhhk........",
        "...khcckkoohhhhhhcccccchk.......",
        "..khcck.kccchhhhccccccccck......",
        "..khck..kcccccccccccccccck......",
        "..khck.kcccccccccccccccccck.....",
        "..khck.kccccdcccccccccccdck.....",
        "..khck.kcccdsdcccccccccdsdk.....",
        "..kcck.kccdsssddccccccdssdk.....",
        "..kcck.kcdsssssssddcddssssk.....",
        "...kcck.kdssssssssssssssssk.....",
        "...kcck.kssssssssssssssssk......",
        "...kdckkpssssssssssssssssk......",
        "...kdkkppssssssssssssssssk......",
        "..kdck.kpssssssssssssssssk......",
        "..kdk...kssssssssssssssssk......",
        "...k....kssssssssssssssspk......",
        "........kssssssssssssssspk......",
        ".........kssssssssssssspk.......",
        ".........kpssssssssssspk........"]
    base = [
        "..........kppsssssppk...........",
        "...........kkpppppkk............",
        ".........kkkpsssspkkk...........",
        "......kkkyypsssssspyykkk........",
        "....kkaaauyypsssspyyuaeekk......",
        "...kaaaaaauyyppppyyuaaaeeek.....",
        "..kaaaaaaaauyyyyyyuaaaaeeeek....",
        "..kaaeaaaaaauuuuuuaaaaaeeeek....",
        ".kaaaeaaaaaaaaaaaaaaaaaekeeek...",
        ".kaaakaaaaaaaaaaaaaaaaeekeeek..."]
    t.mapa(1, 0, topo + base, {
        "k": TINTA, "h": CAB_LUZ, "c": CAB, "d": CAB_SOMBRA, "o": OURO, "s": PELE, "p": PELE_SOMBRA, "q": "#ee9676",
        "r": ARO, "w": BRANCO, "b": BOCA, "m": LABIO, "a": AZUL, "e": AZUL_SOMBRA, "y": OURO, "u": OURO_SOMBRA})
    for x in (10, 18):
        t.px(ARO, (x, 13, 7, 5))
        t.px(BRANCO, (x + 1, 14, 5, 3))
        t.px(TINTA, (x + 2, 14, 2, 3))
        t.px(BRANCO, (x + 2, 14))
        t.px(ARO_LUZ, (x + 1, 13, 2, 1))
    t.px(ARO, (17, 14))
    t.px(PELE_SOMBRA, (17, 17, 1, 1))
    t.px("#ee9676", (10, 19, 2, 1), (23, 19, 2, 1))
    if falando:
        t.mapa(14, 19, ["bbbbbbb", "bwwwwwb", ".bmmmb."], {"b": BOCA, "w": BRANCO, "m": LABIO})
    else:
        t.mapa(14, 19, ["b.....b", ".bbbbb."], {"b": BOCA})
    return t.img


def corpo(falando):
    """C: meio corpo 64x80 à carteira, com braços e gestos."""
    t = Tela(64, 80)
    dy = -1 if falando else 0
    f = lambda pts: [(x, y + dy) for x, y in pts]
    # encosto da cadeira
    t.parte([(17, 43), (47, 43), (47, 62), (17, 62)], AZUL_SOMBRA, AZUL_ESCURO, reta=True)
    # rabo de cavalo
    t.parte(f([(22, 5), (15, 6), (11, 13), (10, 22), (13, 29), (11, 35), (15, 37), (19, 32), (19, 24), (18, 17), (23, 13)]), CAB, CAB_ESCURA, [
        (f([(22, 11), (17, 17), (17, 26), (15, 38), (24, 34), (24, 10)]), CAB_SOMBRA),
        (f([(17, 6), (12, 13), (12, 21), (14, 21), (15, 13), (20, 8)]), CAB_LUZ)])
    # tronco
    t.parte([(26, 39), (20, 41), (17, 46), (18, 64), (46, 64), (47, 46), (44, 41), (38, 39)], AZUL, AZUL_ESCURO, [
        ([(40, 38), (40, 50), (38, 66), (50, 66), (50, 42)], AZUL_SOMBRA),
        ([(24, 41), (20, 44), (20, 50), (22, 50), (24, 45), (27, 43)], AZUL_LUZ)])
    # pescoço e gola
    t.parte([(28, 33), (37, 33), (37, 40), (33, 44), (28, 40)], PELE_SOMBRA, None, reta=True)
    t.mapa(26, 38, ["y...........y", "yy.........yy", "uyy.......yyu", ".uyy.....yyu.", "..uyyy.yyyu..", "...uuyyyuu...", ".....uuu....."], {"y": OURO, "u": OURO_SOMBRA})
    # cabeça
    t.parte(f([(21, 12), (20, 22), (22, 30), (28, 35), (33, 36), (38, 35), (44, 30), (46, 22), (45, 12), (33, 7)]), PELE, PELE_ESCURA, [
        (f([(20, 27), (25, 32), (33, 34), (41, 31), (44, 24), (43, 14), (50, 14), (50, 40), (20, 40)]), PELE_SOMBRA)])
    t.parte(f([(27, 2), (20, 7), (18, 15), (19, 23), (22, 22), (24, 16), (30, 13), (36, 12), (41, 15), (43, 20), (46, 24), (47, 21), (47, 13), (44, 5), (36, 2)]), CAB, CAB_ESCURA, [
        (f([(18, 14), (19, 25), (23, 22), (25, 16), (31, 13), (38, 12), (34, 9), (25, 11)]), CAB_SOMBRA),
        (f([(41, 13), (44, 21), (47, 26), (50, 22), (46, 14)]), CAB_SOMBRA),
        (f([(28, 4), (25, 7), (33, 7), (41, 8), (45, 13), (45, 9), (40, 4)]), CAB_LUZ)])
    t.parte(f([(21, 3), (19, 7), (21, 11), (25, 9), (24, 4)]), OURO, OURO_SOMBRA)
    y = 19 + dy
    t.px(CAB_ESCURA, (25, y - 2, 5, 1), (37, y - 2, 5, 1))
    for x in (24, 36):
        t.px(ARO, (x + 1, y, 6, 6), (x, y + 1, 8, 4))
        t.px(BRANCO, (x + 1, y + 1, 6, 4))
        t.px(TINTA, (x + 3, y + 1, 2, 3))
        t.px(IRIS, (x + 3, y + 3, 2, 1))
        t.px(ARO_LUZ, (x + 2, y, 2, 1))
    t.px(ARO, (32, y + 2, 4, 1), (22, y + 2, 2, 1), (44, y + 2, 2, 1))
    t.px(PELE_SOMBRA, (33, y + 6, 3, 1))
    t.px("#ee9676", (24, y + 7, 3, 2), (41, y + 7, 3, 2))
    if falando:
        t.mapa(30, y + 8, ["bbbbbbbbb", ".bwwwwwb.", ".bblllbb.", "..bbbbb.."], {"b": BOCA, "w": BRANCO, "l": LABIO})
    else:
        t.mapa(30, y + 9, ["b.......b", ".bbbbbbb.", "...lll..."], {"b": BOCA, "l": LABIO})
    # carteira, no desenho da original
    t.parte([(12, 68), (52, 68), (52, 74), (12, 74)], "#003a8c", None, [([(44, 66), (44, 78), (56, 78), (56, 66)], "#002c6b")], reta=True)
    t.px(TINTA, (18, 74, 2, 3), (44, 74, 2, 3))
    t.px("#003a8c", (12, 77, 40, 3))
    t.px("#002c6b", (44, 77, 8, 3))
    t.px("#8fa3c4", (3, 58, 58, 11), (2, 60, 60, 8))
    t.px("#dfeafc", (3, 56, 58, 11), (2, 58, 60, 7))
    t.px("#ffffff", (4, 56, 50, 1))
    # caderno
    t.px("#c9b98a", (25, 59, 17, 7))
    t.px(BRANCO, (25, 58, 17, 7))
    t.px("#9db4d8", (27, 60, 5, 1), (27, 62, 5, 1), (35, 60, 5, 1), (35, 62, 4, 1), (33, 58, 1, 7))
    # braço apoiado na carteira
    t.parte([(20, 43), (15, 47), (12, 55), (13, 61), (18, 62), (21, 56), (23, 49)], AZUL, AZUL_ESCURO, [
        ([(16, 47), (13, 55), (15, 57), (18, 49)], AZUL_LUZ)])
    t.parte([(13, 57), (13, 62), (18, 64), (27, 63), (30, 61), (28, 58), (20, 58)], PELE, PELE_ESCURA, [
        ([(13, 62), (30, 62), (30, 66), (13, 66)], PELE_SOMBRA)])
    if falando:  # outro braço erguido, palma aberta
        t.parte([(43, 43), (42, 50), (47, 55), (54, 54), (56, 49), (52, 46), (48, 43)], AZUL_SOMBRA, AZUL_ESCURO)
        t.parte([(50, 50), (56, 50), (58, 40), (57, 35), (53, 35), (52, 42)], PELE, PELE_ESCURA)
        t.mapa(49, 21, [
            "....kk.kk....",
            "..kkpskpskk..",
            ".kpkpskpskpk.",
            ".kpkpskpskpk.",
            ".kpkpskpskpk.",
            ".kpspssssspk.",
            "kkkpsssssssk.",
            "kpkpssssssk..",
            "kpspssssssk..",
            ".kpsssssssk..",
            "..kpsssssk...",
            "...kpsssk....",
            "....ksssk....",
            "....ksssk....",
            "....ksssk....",
            "....ksssk...."], {"k": PELE_ESCURA, "s": PELE, "p": PELE_LUZ})
    else:
        t.parte([(44, 43), (49, 47), (52, 55), (51, 61), (46, 62), (43, 56), (41, 49)], AZUL_SOMBRA, AZUL_ESCURO)
        t.parte([(51, 57), (51, 62), (46, 64), (38, 63), (35, 61), (37, 58), (44, 58)], PELE, PELE_ESCURA, [
            ([(35, 62), (51, 62), (51, 66), (35, 66)], PELE_SOMBRA)])
    return t.img


ESTILOS = {"a": retrato, "b": bloco, "c": corpo}

if __name__ == "__main__":
    destino = Path(__file__).parent / "propostas"
    destino.mkdir(exist_ok=True)
    for nome, desenha in ESTILOS.items():
        for estado in ("ouvindo", "falando"):
            desenha(estado == "falando").save(destino / f"sofia-{nome}-{estado}.png")
    for estado in ("ouvindo", "pensando", "falando"):
        retrato_na_carteira(estado).save(destino / f"sofia-d-{estado}.png")
