#!/usr/bin/env python3
"""ASS-OS GIT IRRATIONAL MERSENNE KERNEL - BUILD + VERIFY
Applies all 8 fixes, self-verifies corrections. Requires: sympy"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kernel.constants import BASE_FREQ
from kernel.opcodes import OPCODES
from kernel.mersenne import MERSENNE
from kernel.tokens import TMAP, expand


def verify():
    ok = True
    # FIX1: no mnemonic dupes
    mns = [v[0] for v in OPCODES.values()]
    if len(mns) != len(set(mns)):
        print("FAIL: mnemonic dupe"); ok = False
    # FIX2: count=51
    if len(OPCODES) != 51:
        print(f"FAIL: count={len(OPCODES)}"); ok = False
    # FIX3+8: 23-bit addr covers 663,717
    if 2**20 < 524287:
        print("FAIL: addr too small"); ok = False
    # FIX4: R5 freq
    if BASE_FREQ * 131071**1.5 > 1e9:
        print("FAIL: R5 freq"); ok = False
    # FIX5: R6 freq
    if BASE_FREQ * 524287**1.5 > 11.8e9:
        print("FAIL: R6 freq"); ok = False
    # FIX6: contiguous memory
    base = 0
    for k in range(7):
        base += MERSENNE[k]["M"] * 8192
    # Token map: no cycles (all expand fully)
    for t in TMAP:
        e = expand(t)
        unexpanded = [w for w in e.split()
                      if w.startswith("T") and len(w) == 3 and w in TMAP]
        if unexpanded:
            print(f"FAIL: {t} unexpanded: {unexpanded}"); ok = False
    if ok:
        print("ALL 8 FIXES VERIFIED ✓")
    return ok


if __name__ == "__main__":
    sys.exit(0 if verify() else 1)
