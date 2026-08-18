#!/usr/bin/env python3
"""Build the full-width BITMAP for ╰(*°▽°*)╯ , right-anchored on 2026-08-02."""
from datetime import date
H = 7
def g(*r):
    assert len(r) == H and len({len(x) for x in r}) == 1, r
    return list(r)
def cat(*p): return ["".join(x[r] for x in p) for r in range(H)]
GAP = lambda n: g(*["0"*n]*H)

ARM_L = g("10","10","10","11","00","00","00")          # ╰
PAR_L = g("00","01","10","10","10","10","01")          # (
STAR  = g("000","000","000","101","010","101","000")   # *
EYE   = g("00","00","11","00","00","00","00")          # °
MOUTH = g("00000","00000","00000","00000","11111","01110","00100")  # ▽
PAR_R = g("00","10","01","01","01","01","10")          # )
ARM_R = g("01","01","01","11","00","00","00")          # ╯

KAO = cat(ARM_L, GAP(1), PAR_L, GAP(1), STAR, EYE, MOUTH, EYE, STAR, GAP(1), PAR_R, GAP(1), ARM_R)
TILE = cat(GAP(3), KAO)          # gap first => the strip ENDS on the ╯ arm

START = date(1970, 1, 4)         # first Sunday of 1970 (1970-01-01 is a Thursday)
END   = date(2026, 8, 2)         # a Sunday -> exact column boundary
NCOLS = (END - START).days // 7 + 1

reps  = NCOLS // len(TILE[0]) + 2
strip = cat(*([TILE] * reps))
FULL  = [r[-NCOLS:] for r in strip]              # right-anchor on 2026-08-02

assert all(len(r) == NCOLS for r in FULL)
open("bitmap.txt", "w").write(",".join(FULL) + "\n")

lit = sum(r.count("1") for r in FULL)
print(f"columns      : {NCOLS}  ({START} .. {END})")
print(f"glyph / tile : {len(KAO[0])} / {len(TILE[0])} cols")
print(f"lit days     : {lit}   ({lit/(NCOLS*H):.1%} of {NCOLS*H} cells)")
print(f"BITMAP string: {NCOLS*H + 6} bytes")
print("\nleft edge (1970-01-04 →), first 40 cols:")
for r in FULL: print("  " + r[:40].replace("1","█").replace("0","·"))
print("\nright edge (→ 2026-08-02), last 40 cols:")
for r in FULL: print("  " + r[-40:].replace("1","█").replace("0","·"))
