"""The portraits of the quotations page, written to assets/images/quotations/.

Usage, from the repository root (Python 3, standard library only):
    python3 tools/portraits/people.py                 # all of them
    python3 tools/portraits/people.py steve_jobs      # only the ones named

To add an author: write a function named as `speaker.image` in _data/quotations.yml,
mark it @person, and optionally give it an entry in LENSES and SHAPES.
pencil.py holds the drawing strokes and the parts of a face.
"""
import math
import sys

sys.dont_write_bytecode = True   # no __pycache__ in the repository

from pencil import Sketch, catmull, mir, INK

UNKNOWN = "#6a3d9a"   # the colour of "Anonymous" in assets/css/quotations.scss
PEOPLE = {}


def person(f):
    PEOPLE[f.__name__] = f
    return f


def moustache(s, y=60.5, w=9, o=0.6, n=9, droop=2.5):
    for side in (-1, 1):
        s.strands([(50, y - 1.6), (50 + side * w * 0.55, y - 1), (50 + side * w, y + droop * 0.6)],
                  [(50, y + 0.8), (50 + side * w * 0.55, y + 1.6), (50 + side * w * 0.9, y + droop)], n, 0.55, o, 0.25, 0.4)


@person
def steve_jobs(s):
    s.neck(8.5)
    s.turtleneck(0.42)
    s.ears(18, 43)
    s.face(18, 18, 76, 0.95)
    s.line([(32.3, 44), (31.5, 31), (38, 21.5), (50, 18), (62, 21.5), (68.5, 31), (67.7, 44)], 0.7, 0.55)
    temple = [(32.5, 45), (31.5, 33), (36, 26), (38, 30), (36, 36), (35.5, 44)]
    for side in (temple, mir(temple)):
        s.ticks(side, 75, 1.0, 80, 0.45, 0.55)
    s.ticks([(37, 24), (50, 18.5), (63, 24), (58, 25.5), (50, 24), (42, 25.5)], 45, 0.9, 85, 0.4, 0.35)
    s.brows(40, 8.4, 9.5, 4, 1.8, 0.6)
    s.eyes(45.5, 8.4, 6.6, 0.8)
    s.glasses("round", 45.8, 8.7, 6.4, 5.6, 0.65, 0.8, 18)
    s.nose(57, 3.8)
    s.mouth(64.8, 7, 0.9, 0.7)
    s.cheeks(0.4)
    s.ticks([(35, 57), (40, 68), (46, 74), (54, 74), (60, 68), (65, 57), (59, 62), (55, 61), (50, 60), (45, 61), (41, 62)], 190, 0.6, 85, 0.45, 0.45)


@person
def enrico_fermi(s):
    s.neck(8.5)
    s.suit(0.2)
    s.ears(18, 43, 1.05)
    s.face(18, 18, 76.5, 0.88)
    s.line([(32.5, 36), (34, 24), (42, 18.5), (50, 17.5), (58, 18.5), (66, 24), (67.5, 36)], 0.7, 0.55)
    for side in (1, -1):
        a = [(50 + side * 18.6, 47), (50 + side * 20.5, 34), (50 + side * 17, 23), (50 + side * 9, 17.5)]
        b = [(50 + side * 16.8, 45), (50 + side * 15.5, 35), (50 + side * 13, 27), (50 + side * 6, 19.5)]
        s.strands(a, b, 30, 0.6, 0.75, 0.35, 0.6)
    s.strands([(40, 19), (50, 15.5), (60, 19.5)], [(43, 22), (50, 20), (58, 22.5)], 10, 0.45, 0.45)
    s.wrinkles(True, False, 0.25, 28)
    s.brows(40.2, 8.5, 9.5, 5, 1.4, 0.6)
    s.eyes(45.5, 8.3, 6.6, 0.85)
    s.nose(57.8, 3.8, 44)
    s.mouth(65, 7.2, 1.2, 0.65)
    s.cheeks(0.5)


@person
def stephen_hawking(s):
    s.transform = "rotate(11 50 70)"
    s.neck(8.5)
    s.shoulders(0.2)
    s.fill([(39, 77), (45, 88), (50, 80), (55, 88), (61, 77), (50, 82)])
    for side in (-1, 1):
        s.line([(50 + side * 9, 75), (50 + side * 13, 82), (50 + side * 6, 88), (50, 81)], 0.8, 0.8)
    s.ears(18, 43, 1.1)
    s.face(18, 19, 76, 0.85)
    hair = [(31, 47), (28, 32), (34, 20), (47, 16), (61, 17), (70, 27), (70, 45), (66, 33), (58, 30), (46, 34), (38, 30), (34, 36)]
    s.fill(hair)
    s.strands([(34, 27), (48, 16.5), (67, 24), (70, 44)], [(38, 31), (52, 27), (65, 31), (67, 40)], 52, 0.6, 0.6, 0.5)
    s.strands([(36, 29), (30, 30), (30, 46)], [(37, 30), (34, 35), (33, 45)], 16, 0.6, 0.65)
    s.strands([(37, 29), (46, 35), (60, 26)], [(36, 27), (48, 22), (66, 25)], 18, 0.55, 0.5)
    s.brows(39.8, 8.8, 9.5, 4, 1.8, 0.5)
    s.eyes(45.8, 8.8, 6.4, 0.75)
    s.glasses("square", 46, 9, 7.4, 5.4, 0.8, 0.85, 18)
    s.nose(57.5, 4)
    s.line([(41, 65.5), (46, 66.5), (52, 65), (58, 62.5), (60.5, 60)], 0.95, 0.9, amp=0.2)
    s.line([(44, 68), (50, 69.5), (56, 66.5)], 0.6, 0.55, 1)
    s.line([(45, 63.6), (50, 62.8), (56, 61.8)], 0.5, 0.4, 1)
    s.cheeks(0.45)


@person
def leonardo_da_vinci(s):
    hair = [(32, 30), (23, 50), (19, 72), (12, 92), (30, 100), (70, 100), (88, 92), (81, 72), (77, 50), (68, 30), (50, 24)]
    s.fill(hair)
    for side in (1, -1):
        s.strands([(50 + side * 17, 30), (50 + side * 27, 48), (50 + side * 28, 72), (50 + side * 38, 94)],
                  [(50 + side * 15, 42), (50 + side * 17, 60), (50 + side * 22, 78), (50 + side * 18, 98)], 34, 0.55, 0.5, 1.2, 1.2)
    s.face(18, 17, 74, 0.9, outline_from=26)
    s.line([(32, 34), (33, 24), (41, 18), (50, 16.5), (59, 18), (67, 24), (68, 34)], 0.8, 0.7)
    s.wrinkles(True, False, 0.45, 26)
    s.brows(39.6, 8.5, 10.5, 9, 2.4, 0.5, 0.6)
    s.eyes(45.6, 8.4, 6.2, 0.8)
    s.wrinkles(False, True, 0.4)
    s.hatch([(37, 42), (46, 43), (46, 45), (38, 45)], 20, 1.2, 0.4, 0.35)
    s.hatch([(54, 43), (63, 42), (62, 45), (54, 45)], 20, 1.2, 0.4, 0.4)
    s.nose(58, 4.2, 43, 0.8)
    beard = [(34, 53), (40, 60), (50, 60), (60, 60), (66, 53), (69, 70), (63, 84), (58, 96), (50, 102), (41, 95), (36, 83), (31, 69)]
    s.fill(beard)
    s.line([(44, 65.5), (50, 64.5), (56, 65.5)], 0.9, 0.85)
    moustache(s, 62, 14, 0.6, 14, 8)
    for side in (1, -1):
        s.strands([(50 + side * 16, 54), (50 + side * 20, 70), (50 + side * 12, 86), (50 + side * 8, 98)],
                  [(50 + side * 2, 68), (50 + side * 5, 76), (50, 86), (50 + side, 100)], 26, 0.5, 0.5, 1.1, 1.1)


@person
def nelson_mandela(s):
    s.neck(9, 0.14)
    s.shoulders(0.12)
    for x, y in [(22, 92), (33, 85), (30, 101), (42, 96), (50, 105), (59, 96), (67, 85), (78, 92), (71, 101)]:
        s.line([(x, y - 4), (x + 3.5, y), (x, y + 4), (x - 3.5, y)], 0.8, 0.75, 1, 0.3, closed=True)
        s.hatch([(x, y - 2.4), (x + 2, y), (x, y + 2.4), (x - 2, y)], 45, 0.9, 0.5, 0.6, ragged=0.2)
    s.line([(41, 78), (50, 85), (59, 78)], 0.9, 0.85)
    s.ears(19, 43, 1.05, 0.14)
    s.face(19, 19, 76, 1.02, tone=0.13)
    crown = [(31, 40), (30, 27), (38, 18), (50, 15), (62, 18), (70, 27), (69, 40), (65, 30), (57, 26), (50, 27), (43, 26), (35, 30)]
    s.fill(crown)
    s.curls(crown, 130, 1.3, 0.45, 0.45)
    s.brows(40, 8.8, 9, 3, 2.0, 0.45)
    s.eyes(45.6, 8.8, 6.6, 0.45)
    s.wrinkles(True, True, 0.45, 30)
    s.nose(57.2, 4.8)
    s.grin(62.5, 9.5, 6.5)
    s.cheeks(0.7, 55)


@person
def martin_luther_king(s):
    s.neck(10.5, 0.15)
    s.suit(0.34)
    s.ears(19.5, 43, 0.95, 0.15)
    s.face(19.5, 18, 76, 1.12, tone=0.14)
    crown = [(31, 42), (29.5, 27), (37, 17.5), (50, 15.5), (63, 17.5), (70.5, 27), (69, 42), (66, 29), (58, 26), (50, 27), (42, 26), (34, 29)]
    s.fill(crown)
    s.fill(crown, INK, 0.45)
    s.curls(crown, 190, 0.9, 0.55, 0.75)
    s.brows(40.2, 8.8, 10, 5, 1.6, 0.6)
    s.eyes(45.6, 8.8, 6.8, 0.9)
    s.nose(56.8, 5)
    moustache(s, 61.3, 8.5, 0.85, 14, 1.6)
    s.mouth(64.8, 7.2, 0.5, 1.2)


@person
def george_bernard_shaw(s):
    s.neck(8.5)
    s.suit(0.22)
    s.ears(18, 43, 1.1)
    s.face(18, 19, 74, 0.9)
    crown = [(31, 45), (26, 30), (33, 18), (44, 11), (58, 11), (69, 19), (73, 31), (69, 45), (66, 29), (56, 24), (44, 25), (35, 32)]
    s.fill(crown)
    s.strands([(33, 30), (38, 14), (56, 10), (70, 22)], [(35, 32), (44, 23), (58, 22), (66, 31)], 30, 0.5, 0.45, 0.8, 1.2)
    for side in (1, -1):
        s.strands([(50 + side * 16, 26), (50 + side * 24, 32), (50 + side * 19, 46)],
                  [(50 + side * 15, 28), (50 + side * 17, 36), (50 + side * 17.5, 44)], 14, 0.5, 0.5, 0.7, 1)
    s.wrinkles(True, False, 0.35, 29)
    s.eyes(46, 8.4, 6.2, 0.75)
    for side in (1, -1):
        s.strands([(50 + side * 4, 42), (50 + side * 9, 37.5), (50 + side * 16, 37)],
                  [(50 + side * 4.5, 43), (50 + side * 9, 40.5), (50 + side * 14, 43)], 14, 0.45, 0.55, 0.3, 0.7)
    s.wrinkles(False, True, 0.35)
    s.nose(57.5, 4.2)
    beard = [(32, 52), (40, 60), (50, 60), (60, 60), (68, 52), (68, 68), (61, 82), (50, 91), (39, 82), (32, 68)]
    s.fill(beard)
    s.line([(45.5, 66), (50, 65), (54.5, 66)], 0.9, 0.85)
    moustache(s, 62, 14, 0.5, 14, 6)
    for side in (1, -1):
        s.strands([(50 + side * 18, 52), (50 + side * 19, 68), (50 + side * 11, 82), (50 + side * 3, 92)],
                  [(50 + side * 3, 68), (50 + side * 6, 74), (50 + side * 3, 80), (50, 90)], 24, 0.45, 0.45, 0.8, 1)
    s.line([(31.5, 54), (32, 68), (39, 82), (50, 91), (61, 82), (68, 68), (68.5, 54)], 0.7, 0.55, 1, 0.9)


@person
def jk_rowling(s):
    hair = [(31, 34), (26, 58), (22, 84), (34, 94), (50, 80), (66, 94), (79, 84), (74, 58), (70, 30), (59, 15), (43, 15)]
    s.fill(hair)
    for side in (1, -1):
        s.strands([(50 + side * 8, 16), (50 + side * 22, 32), (50 + side * 23, 60), (50 + side * 30, 88)],
                  [(50 + side * 12, 24), (50 + side * 16, 40), (50 + side * 13, 62), (50 + side * 17, 92)], 44, 0.55, 0.45, 1.1, 1.1)
    s.neck(7.5)
    s.shoulders(0.3)
    s.fill([(42, 76), (50, 90), (58, 76), (50, 80)])
    s.line([(42, 77), (50, 90), (58, 77)], 0.9, 0.8)
    s.face(17, 19, 74, 0.82, outline_from=34)
    s.strands([(56, 17), (42, 21), (34, 34), (33, 50)], [(55, 22), (47, 28), (37, 38), (34, 46)], 26, 0.55, 0.5, 0.5, 0.8)
    s.strands([(56, 17), (66, 23), (68, 38), (68, 52)], [(54, 22), (60, 29), (64, 40), (67, 50)], 24, 0.55, 0.5, 0.5, 0.8)
    s.brows(40.8, 8.2, 9, 3, 1.8, 0.45)
    s.eyes(45.6, 8, 7, 1.0)
    for x in (42, 58):
        s.line([(x - 3.4, 45.4), (x - 4.6, 44)], 0.6, 0.6, 1, 0.1)
    s.nose(56.4, 3)
    s.mouth(63.6, 6.6, 1.2, 1.15)
    s.hatch([(44.5, 63.8), (48.4, 62), (50, 62.6), (51.6, 62), (55.5, 63.8), (52, 66), (50, 66.6), (48, 66)], 70, 0.9, 0.5, 0.45, ragged=0.1)


def toga(s):
    s.shoulders(0.05)
    for a in ([(16, 92), (34, 86), (50, 92), (66, 80)], [(20, 102), (40, 94), (58, 98), (76, 84)],
              [(30, 80), (38, 90), (48, 104)], [(68, 80), (62, 92), (64, 105)], [(79, 86), (74, 96), (78, 106)]):
        s.line(a, 0.8, 0.75)
    s.hatch([(30, 82), (50, 92), (64, 82), (58, 98), (40, 94)], -50, 2, 0.5, 0.3)


@person
def plutarch(s):
    s.neck(10)
    toga(s)
    s.ears(19, 43)
    s.face(19, 18, 76, 1.0)
    crown = [(30, 46), (27, 30), (34, 18), (50, 13), (66, 18), (73, 30), (70, 46), (65, 32), (58, 26), (50, 28), (42, 26), (35, 32)]
    s.fill(crown)
    s.curls(crown, 95, 2.2, 0.55, 0.6)
    s.wrinkles(True, False, 0.35, 31)
    s.brows(40, 8.5, 10, 5, 1.4, 0.5)
    s.eyes(45.6, 8.5, 6.6, 0.85, iris=False)
    s.nose(57.6, 4.2, 43)
    beard = [(32, 52), (37, 60), (44, 61), (50, 59.5), (56, 61), (63, 60), (68, 52), (68, 66), (60, 78), (50, 83), (40, 78), (32, 66)]
    s.fill(beard)
    moustache(s, 62, 10, 0.55, 10, 4)
    s.line([(46, 65.6), (50, 64.8), (54, 65.6)], 0.9, 0.85)
    s.curls(beard[:2] + [(42, 68), (50, 69), (58, 68)] + beard[5:], 120, 1.7, 0.5, 0.55)


@person
def horace(s):
    s.neck(10)
    toga(s)
    s.ears(19, 43)
    s.face(19, 18, 75.5, 1.08)
    crown = [(31, 44), (29, 28), (37, 18), (50, 15), (63, 18), (71, 28), (69, 44), (65, 31), (58, 29), (50, 30), (42, 29), (35, 31)]
    s.fill(crown)
    for side in (1, -1):
        s.strands([(50 + side * 2, 18), (50 + side * 16, 22), (50 + side * 20, 42)],
                  [(50 + side * 4, 29), (50 + side * 13, 29), (50 + side * 17, 40)], 26, 0.55, 0.55, 0.8, 1)
    # laurel wreath
    for side in (1, -1):
        stem = [(50 + side * 21, 42), (50 + side * 20, 30), (50 + side * 13, 22), (50 + side * 3, 19)]
        s.line(stem, 0.7, 0.8, 1)
        for x, y, dx, dy in ((20.6, 37, 3, -6), (19.6, 31, 4, -5), (16.5, 26, 5, -3.5), (11.5, 22, 5, -1.5), (6, 20, 5, -.6),
                             (20.4, 38, -4, -5), (18.6, 30, -5, -3), (14, 24.5, -5, -1), (8, 21, -5, 1)):
            bx, by, tx, ty = 50 + side * x, y, 50 + side * (x + dx), y + dy
            mx, my = (bx + tx) / 2, (by + ty) / 2
            leaf = [(bx, by), (mx - dy * 0.22 * side, my + dx * 0.22), (tx, ty), (mx + dy * 0.22 * side, my - dx * 0.22)]
            s.fill(leaf)
            s.line(leaf, 0.6, 0.8, 1, 0.15, closed=True)
            s.line([(bx, by), (tx, ty)], 0.4, 0.55, 1, 0.1, over=0)
    s.brows(40.4, 8.5, 9.5, 4, 1.5, 0.45)
    s.eyes(45.8, 8.5, 6.6, 0.85, iris=False)
    s.nose(57.4, 4.2, 43)
    s.mouth(65, 6.8, 0.6, 1.0)
    s.cheeks(0.3)


@person
def margherita_hack(s):
    s.neck(8.5)
    s.shoulders(0.2, 2.4, 0)
    s.line([(40, 77), (50, 83), (60, 77)], 1.0, 0.85)
    s.line([(38.5, 80), (50, 87), (61.5, 80)], 0.6, 0.5, 1)
    s.ears(18, 44)
    s.face(18, 20, 75, 1.0)
    crown = [(29, 55), (26, 34), (34, 20), (50, 14), (66, 20), (74, 34), (71, 55), (66, 44), (65, 32), (56, 29), (44, 34), (36, 33), (34, 46)]
    s.fill(crown)
    s.strands([(58, 16), (36, 20), (30, 38), (29, 55)], [(56, 25), (44, 32), (35, 36), (34, 50)], 40, 0.5, 0.45, 0.8, 1)
    s.strands([(58, 16), (70, 26), (72, 40), (71, 55)], [(56, 24), (62, 31), (66, 38), (66, 50)], 34, 0.5, 0.45, 0.8, 1)
    s.brows(40.6, 8.4, 8.5, 2, 1.8, 0.45)
    s.eyes(46, 8.4, 6.2, 0.7)
    s.wrinkles(True, True, 0.4, 33)
    s.nose(57.6, 4)
    s.mouth(64.8, 7.6, 1.8, 0.6)
    s.cheeks(0.65)
    s.line([(43, 70), (50, 72), (57, 70)], 0.45, 0.35, 1)


@person
def osho(s):
    s.neck(9)
    s.shoulders(0.04)
    for a in ([(22, 104), (30, 88), (41, 80)], [(78, 104), (70, 88), (59, 80)], [(36, 106), (40, 94)], [(64, 106), (60, 94)]):
        s.line(a, 0.8, 0.7)
    s.face(18, 20, 74, 0.95)
    for side in (1, -1):
        s.strands([(50 + side * 18, 34), (50 + side * 24, 52), (50 + side * 22, 66), (50 + side * 30, 80)],
                  [(50 + side * 17, 40), (50 + side * 18, 52), (50 + side * 17, 66), (50 + side * 19, 76)], 20, 0.5, 0.5, 1, 1)
    cap = [(31, 35), (31, 22), (40, 13), (52, 11), (63, 15), (70, 24), (69, 35), (60, 31), (50, 30), (40, 31)]
    s.fill(cap)
    s.fill(cap, INK, 0.16)
    s.hatch(cap, 80, 1.7, 0.55, 0.45)
    s.line(cap, 0.9, 0.8, 2, closed=True)
    s.line([(31, 35), (40, 31), (50, 30), (60, 31), (69, 35)], 0.9, 0.8)
    s.line([(31.5, 30), (40, 26.5), (50, 25.5), (60, 26.5), (68.8, 30)], 0.7, 0.6, 1)
    s.brows(39.8, 8.8, 9.5, 3, 2.6, 0.45)
    s.eyes(45.2, 8.6, 7.6, 1.45)
    s.wrinkles(False, True, 0.35)
    s.nose(57.4, 4.4)
    beard = [(32, 52), (40, 60), (50, 60), (60, 60), (68, 52), (73, 70), (66, 86), (56, 98), (50, 101), (44, 98), (34, 86), (27, 70)]
    s.fill(beard)
    s.line([(45.5, 66), (50, 65), (54.5, 66)], 0.9, 0.85)
    moustache(s, 62, 14, 0.55, 14, 8)
    for side in (1, -1):
        s.strands([(50 + side * 18, 52), (50 + side * 23, 70), (50 + side * 14, 86), (50 + side * 5, 100)],
                  [(50 + side * 3, 68), (50 + side * 7, 76), (50 + side * 3, 86), (50, 98)], 26, 0.45, 0.5, 1.1, 1)


@person
def carl_sagan(s):
    s.neck(8.5)
    s.shoulders(0.18, 1.7, 90)
    for side in (1, -1):
        s.line([(50 + side * 9, 77), (50 + side * 16, 86), (50 + side * 11, 89), (50 + side * 5, 106)], 0.8, 0.8)
    collar = [(41, 70), (50, 76), (59, 70), (60, 80), (50, 85), (40, 80)]
    s.fill(collar)
    s.line(collar, 0.85, 0.8, 1, closed=True)
    s.line([(40.5, 75), (50, 80.5), (59.5, 75)], 0.6, 0.55, 1)
    s.ears(18.5, 43)
    s.face(18.5, 19, 77, 0.95)
    hair = [(30, 50), (27, 30), (35, 17), (50, 12), (66, 16), (73, 29), (71, 49), (66, 38), (65, 29), (54, 30), (44, 28), (36, 32), (34, 42)]
    s.fill(hair)
    s.strands([(37, 26), (48, 13), (68, 19), (72, 40)], [(36, 32), (50, 28), (65, 29), (68, 40)], 60, 0.6, 0.65, 0.6, 1)
    s.strands([(38, 25), (30, 28), (30, 50)], [(37, 32), (34, 35), (33.5, 46)], 20, 0.6, 0.7)
    s.brows(40.2, 8.5, 10.5, 6, 1.4, 0.55)
    s.eyes(45.6, 8.5, 6.6, 0.8)
    s.nose(58.4, 4.4, 43, 0.4)
    s.mouth(65.6, 7.8, 1.5, 0.9)
    s.cheeks(0.55, 57)


@person
def neil_degrasse_tyson(s):
    s.neck(10.5, 0.16)
    s.suit(0.34)
    for x, y in ((50, 88), (48.6, 95), (51.8, 99)):
        s.disc(x, y, 1.1, 0.95, "#fbf9f4")
    s.ears(20, 43, 0.95, 0.16)
    s.face(20, 19, 76, 1.12, tone=0.15)
    crown = [(30, 42), (28, 27), (36, 16), (50, 13), (64, 16), (72, 27), (70, 42), (66, 30), (58, 26.5), (50, 27), (42, 26.5), (34, 30)]
    s.fill(crown)
    s.fill(crown, INK, 0.3)
    s.curls(crown, 180, 1.3, 0.55, 0.65)
    s.brows(40, 9, 10, 4, 2.2, 0.55)
    s.eyes(45.4, 9, 7, 0.85)
    s.nose(56.6, 5.2)
    s.grin(64, 8.5, 4.5)
    moustache(s, 61.2, 10, 0.9, 16, 2.6)
    s.cheeks(0.6, 55)


@person
def la_rochefoucauld(s):
    hair = [(33, 26), (22, 40), (20, 62), (14, 84), (28, 96), (40, 80), (60, 80), (72, 96), (86, 84), (80, 62), (78, 40), (67, 26), (50, 14)]
    s.fill(hair)
    s.fill(hair, INK, 0.14)
    for side in (1, -1):
        s.curls([(50 + side * 17, 30), (50 + side * 28, 46), (50 + side * 33, 82), (50 + side * 22, 95), (50 + side * 13, 76), (50 + side * 17, 52)], 110, 2.4, 0.55, 0.65)
    s.neck(8.5)
    s.shoulders(0.3)
    s.face(17.5, 20, 74, 0.95, outline_from=34)
    s.strands([(50, 17), (36, 22), (31, 40), (27, 58)], [(50, 24), (42, 27), (35, 40), (33, 56)], 30, 0.6, 0.6, 1.1, 1)
    s.strands([(50, 17), (64, 22), (69, 40), (73, 58)], [(50, 24), (58, 27), (65, 40), (67, 56)], 30, 0.6, 0.6, 1.1, 1)
    s.brows(40.4, 8.2, 9, 3, 2, 0.5)
    s.eyes(45.6, 8.2, 6.6, 0.85)
    s.nose(58, 3.6, 43, 0.9)
    for side in (1, -1):
        s.strands([(50 + side * 0.6, 61), (50 + side * 4, 60.6), (50 + side * 8.5, 62)],
                  [(50 + side * 1, 62), (50 + side * 4, 61.8), (50 + side * 7, 62.6)], 5, 0.55, 0.7, 0.15, 0.2)
    s.mouth(65.2, 5.8, 0.4, 1.1)
    collar = [(38, 76), (50, 81), (62, 76), (66, 90), (56, 93), (51, 86), (50, 94), (49, 86), (44, 93), (34, 90)]
    s.fill(collar)
    s.line(collar, 0.85, 0.85, 1, closed=True)
    for x in (39, 44, 56, 61):
        s.line([(50 + (x - 50) * 0.5, 81), (x, 90)], 0.5, 0.5, 1)


@person
def jose_saramago(s):
    s.neck(8.5)
    s.suit(0.26)
    s.ears(18.5, 43, 1.2)
    s.face(18.5, 16, 76, 0.9, outline_from=26)
    s.line([(31.5, 36), (33, 23), (41, 16.5), (50, 15), (59, 16.5), (67, 23), (68.5, 36)], 0.85, 0.75)
    for side in (1, -1):
        s.strands([(50 + side * 17, 30), (50 + side * 21, 40), (50 + side * 19, 53)],
                  [(50 + side * 15, 34), (50 + side * 16.5, 42), (50 + side * 17.5, 50)], 20, 0.45, 0.5, 0.5, 0.8)
    s.wrinkles(True, False, 0.35, 26)
    s.brows(39, 8.8, 9, 3, 1.8, 0.45)
    s.eyes(46.2, 8.8, 5.8, 0.65)
    s.glasses("square", 46.4, 9.2, 8, 6.4, 1.0, 0.9, 18.5)
    s.wrinkles(False, True, 0.25)
    s.nose(58.6, 4.6)
    s.mouth(66.4, 6.8, -0.1, 0.45)
    s.cheeks(0.6, 57)


@person
def theodor_adorno(s):
    s.neck(10.5)
    s.suit(0.26)
    s.ears(20.5, 43)
    s.face(20.5, 16, 75, 1.12, outline_from=27)
    s.line([(29.8, 38), (31, 24), (40, 16.5), (50, 15), (60, 16.5), (69, 24), (70.2, 38)], 0.85, 0.75)
    for side in (1, -1):
        s.strands([(50 + side * 19, 32), (50 + side * 23, 41), (50 + side * 21, 50)],
                  [(50 + side * 17.5, 35), (50 + side * 18.5, 42), (50 + side * 20, 49)], 16, 0.5, 0.6, 0.4, 0.7)
    s.brows(39.6, 9, 9.5, 4, 2, 0.55)
    s.eyes(45.8, 9, 7, 1.1)
    s.glasses("round", 46, 9.6, 7.6, 6.8, 1.05, 0.9, 20.5)
    s.nose(57, 4.6)
    s.mouth(64.6, 6.4, 0.2, 1.0)
    s.cheeks(0.5)
    s.line([(41, 72), (50, 74.5), (59, 72)], 0.6, 0.5, 1)


@person
def arthur_ashe(s):
    s.neck(9, 0.16)
    s.shoulders(0.03)
    for side in (1, -1):
        collar = [(50 + side * 9, 76), (50 + side * 17, 84), (50 + side * 7, 89), (50, 82)]
        s.fill(collar)
        s.line(collar, 0.9, 0.85, 1, closed=True)
    s.line([(50, 82), (50, 104)], 0.7, 0.7, 1)
    s.ears(18, 43, 1.0, 0.17)
    s.face(18, 19, 76.5, 0.88, tone=0.16)
    crown = [(30, 44), (27, 27), (36, 15), (50, 11.5), (64, 15), (73, 27), (70, 44), (66, 30), (58, 27), (50, 28), (42, 27), (34, 30)]
    s.fill(crown)
    s.fill(crown, INK, 0.28)
    s.curls(crown, 210, 1.2, 0.55, 0.65)
    s.brows(39.4, 8.6, 9.5, 4, 1.6, 0.5)
    s.eyes(45.8, 8.6, 6.4, 0.8)
    s.glasses("square", 46, 9, 7.6, 6, 0.9, 0.9, 18)
    s.nose(57.6, 4.4)
    s.mouth(65, 6.8, 0.8, 1.2)


@person
def mahatma_gandhi(s):
    s.neck(7, 0.12)
    s.shoulders(0.02)
    # shawl
    for a in ([(14, 100), (26, 86), (42, 80), (58, 96), (66, 108)], [(86, 100), (74, 86), (59, 80), (50, 88)],
              [(20, 108), (34, 92), (50, 100)], [(70, 108), (72, 96), (82, 90)]):
        s.line(a, 0.8, 0.75)
    s.hatch([(30, 84), (44, 82), (60, 98), (48, 104), (34, 94)], -48, 2.0, 0.5, 0.3)
    s.ears(18, 42, 1.35, 0.1)
    s.face(18, 18, 75, 0.88, tone=0.09, outline_from=28)
    s.line([(32, 36), (33.5, 24), (41, 18.5), (50, 17), (59, 18.5), (66.5, 24), (68, 36)], 0.85, 0.75)
    for side in (1, -1):
        s.ticks([(50 + side * 18, 34), (50 + side * 17.5, 48), (50 + side * 14.5, 44), (50 + side * 14.5, 34)], 28, 1.0, 85, 0.45, 0.4)
    s.wrinkles(True, False, 0.3, 27)
    s.brows(40, 8.6, 9, 3, 2.0, 0.45)
    s.eyes(45.8, 8.6, 6.4, 0.7)
    s.glasses("round", 46, 9, 6.8, 6.0, 0.9, 0.9, 18)
    s.nose(57.4, 4)
    moustache(s, 61.5, 9.5, 0.65, 14, 3)
    s.mouth(65.6, 7, 1.6, 0.7)
    s.cheeks(0.5)


@person
def yoko_ono(s):
    hair = [(31, 34), (24, 56), (20, 92), (34, 100), (50, 84), (66, 100), (80, 92), (76, 56), (69, 34), (50, 24)]
    s.fill(hair)
    s.fill(hair, INK, 0.35)
    for side in (1, -1):
        s.strands([(50 + side * 14, 27), (50 + side * 23, 44), (50 + side * 26, 70), (50 + side * 31, 96)],
                  [(50 + side * 17, 34), (50 + side * 17, 52), (50 + side * 14, 72), (50 + side * 18, 98)], 48, 0.6, 0.65, 0.9, 1)
    s.neck(7.5)
    s.shoulders(0.45)
    s.face(17, 20, 75, 0.9, outline_from=34)
    for side in (1, -1):
        s.strands([(50 + side * 3, 27), (50 + side * 13, 32), (50 + side * 17.5, 46), (50 + side * 17, 62)],
                  [(50 + side * 8, 27), (50 + side * 16, 32), (50 + side * 19.5, 46), (50 + side * 20, 64)], 16, 0.6, 0.7, 0.4, 0.6)
    # tinted glasses
    for x in (41.5, 58.5):
        lens = [(x + 6.4 * math.cos(a * math.pi / 4), 46.5 + 5.6 * math.sin(a * math.pi / 4)) for a in range(8)]
        s.fill(lens, INK, 0.72)
        s.line(lens, 0.9, 0.9, amp=0.2, closed=True)
        s.line([(x - 3.6, 45), (x - 2, 43.2)], 0.9, 0.85, 1, 0.1, over=0)
    s.line([(47.9, 45), (50, 43.8), (52.1, 45)], 0.8, 0.85, 1, 0.2)
    s.brows(38.2, 8.6, 9, 3, 1.6, 0.5)
    s.nose(58, 3.2, 47)
    s.mouth(65.5, 6.4, 0.9, 1.15)
    # brimmed hat
    crown = [(34, 31), (35, 16), (41, 10), (50, 12), (59, 10), (65, 16), (66, 31), (50, 28)]
    brim = [(21, 33), (32, 28.5), (50, 26.5), (68, 28.5), (79, 33), (66, 34.5), (50, 32.5), (34, 34.5)]
    for shape in (crown, brim):
        s.fill(shape)
        s.fill(shape, INK, 0.45)
        s.hatch(shape, 70, 1.4, 0.6, 0.6)
        s.line(shape, 0.9, 0.85, closed=True)
    s.line([(34.5, 26), (50, 23), (65.5, 26)], 1.6, 0.9, 1)


def icon_shapes():
    """Head and shoulders of the two icons."""
    head = [(50 + 17 * math.cos(a * math.pi / 4), 35 + 17 * math.sin(a * math.pi / 4)) for a in range(8)]
    body = [(19, 98), (21, 75), (32, 62), (50, 57), (68, 62), (79, 75), (81, 98), (50, 101)]
    return head, body


@person
def user(s):
    """The generic icon, for a speaker without a portrait: a plain head and shoulders."""
    s.warp = lambda x, y: (x, y)   # an icon, not a caricature
    for shape in icon_shapes():
        s.fill(shape)
        s.fill(shape, INK, 0.3)
        s.hatch(shape, 50, 1.8, 0.7, 0.6)
        s.line(shape, 1.2, 0.9, closed=True)


@person
def anonymous(s):
    """The icon of an unknown author: dashed outline and question mark, in the colour of "Anonymous"."""
    s.warp = lambda x, y: (x, y)
    s.ink = UNKNOWN
    head, body = icon_shapes()
    s.fill(body, UNKNOWN, 0.12)
    s.hatch(body, 50, 2.6, 0.7, 0.45)
    s.fill(head)
    for shape in (head, body):
        outline = catmull(shape, True)
        for i in range(0, len(outline) - 2, 4):   # dashes
            s.line(outline[i:i + 3], 1.6, 0.95, amp=0.25, over=0)
    s.line([(43.5, 30), (45.5, 25.5), (50.5, 24), (55, 26), (56, 30.5), (53.5, 34), (50.5, 36.5), (50, 40)], 3.4, 0.95, amp=0.25)
    s.disc(50, 46, 2.4, 0.95, UNKNOWN)


# What a caricaturist would blow up in each face.
# Never enlarge a feature where that echoes an ethnic or racial stereotype (noses, lips),
# or one tied to an illness or disability: pick hair, glasses, forehead or eyes instead.
def eyes(k, r=11.5, gap=8.8):
    return [(50 - gap, 45.5, r, k), (50 + gap, 45.5, r, k)]


def nose(k, r=10):
    return [(50, 55, r, k)]


def mouth(k, r=13):
    return [(50, 65, r, k)]


def dome(k, r=24):
    return [(50, 27, r, k)]


LENSES = {
    "steve_jobs": eyes(0.75, 13.5) + dome(0.4),
    "enrico_fermi": dome(0.45) + nose(0.9, 12) + eyes(0.3) + mouth(0.2),
    "stephen_hawking": eyes(0.8, 14) + [(50, 20, 24, 0.3)],
    "leonardo_da_vinci": nose(0.95, 12) + eyes(0.45) + dome(0.3),
    "nelson_mandela": [(50, 24, 26, 0.3)] + eyes(0.4) + mouth(0.3, 15),
    "martin_luther_king": dome(0.35) + eyes(0.6, 12),
    "george_bernard_shaw": eyes(0.6, 14) + nose(0.85, 11) + [(50, 80, 24, 0.3)],
    "jk_rowling": eyes(0.85, 12) + mouth(0.35) + [(50, 18, 28, 0.25)],
    "plutarch": nose(0.9, 12) + eyes(0.4) + [(50, 74, 22, 0.35)],
    "horace": nose(1.0, 12) + eyes(0.45) + [(50, 75, 13, 0.55)],
    "margherita_hack": mouth(0.6, 15) + eyes(0.6) + nose(0.2),
    "osho": eyes(0.95, 12) + nose(0.45) + [(50, 82, 26, 0.3)],
    "carl_sagan": [(52, 17, 26, 0.45)] + eyes(0.55) + mouth(0.3),
    "neil_degrasse_tyson": [(50, 20, 26, 0.3)] + eyes(0.55) + mouth(0.3, 15),
    "la_rochefoucauld": nose(1.1, 12) + eyes(0.5),
    "jose_saramago": eyes(0.65, 14, 9.6) + [(29, 49, 10, 0.9), (71, 49, 10, 0.9)] + nose(0.65, 11),
    "theodor_adorno": dome(0.55) + eyes(0.7, 14, 10),
    "arthur_ashe": eyes(0.8, 14.5, 9.4) + [(50, 18, 28, 0.35)],
    "mahatma_gandhi": eyes(0.6, 13) + [(31, 47, 11, 0.6), (69, 47, 11, 0.6)] + dome(0.3),
    "yoko_ono": [(50, 18, 28, 0.35)],
}

SHAPES = {   # head width, head height, chin
    "steve_jobs": (0.98, 1.03, -0.08),
    "enrico_fermi": (0.9, 1.08, -0.14),
    "stephen_hawking": (0.95, 1.0, -0.12),
    "leonardo_da_vinci": (1.0, 1.02, 0.0),
    "nelson_mandela": (1.05, 0.98, 0.04),
    "martin_luther_king": (1.04, 0.99, 0.06),
    "george_bernard_shaw": (0.94, 1.06, 0.0),
    "jk_rowling": (0.98, 1.0, -0.18),
    "plutarch": (1.04, 1.0, 0.0),
    "horace": (1.08, 0.96, 0.1),
    "margherita_hack": (1.04, 0.97, 0.08),
    "osho": (1.0, 1.0, 0.0),
    "carl_sagan": (0.9, 1.08, -0.04),
    "neil_degrasse_tyson": (1.05, 0.99, 0.06),
    "la_rochefoucauld": (0.92, 1.06, -0.12),
    "jose_saramago": (0.93, 1.07, -0.1),
    "theodor_adorno": (1.12, 0.96, 0.12),
    "arthur_ashe": (0.94, 1.05, -0.12),
    "mahatma_gandhi": (0.95, 1.0, -0.14),
    "yoko_ono": (0.98, 1.0, -0.1),
}


if __name__ == "__main__":
    for name in sys.argv[1:] or PEOPLE:
        sk = Sketch(name)
        sk.lenses = LENSES.get(name, [])
        sk.shape = SHAPES.get(name, (1.0, 1.0, 0.0))
        PEOPLE[name](sk)
        sk.save()
