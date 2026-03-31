#!/usr/bin/env python3
"""TEST 4+8+9: Frequencies, phi constants, Euler's identity."""

import math

PASS = FAIL = 0
BF = 7.83

def test(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  ✓ {name}")
    else: FAIL += 1; print(f"  ✗ {name} — {detail}")

def run():
    global PASS, FAIL
    PASS = FAIL = 0

    print("\n" + "="*60 + "\n  TEST 4: CYMATIC FREQUENCIES\n" + "="*60)
    FREQ = [(0,3,40.7),(1,7,145.0),(2,31,1351.5),(3,127,11206.4),
            (4,8191,5804617),(5,131071,371553778),(6,524287,2972455735)]
    for r,m,exp in FREQ:
        c = BF*m**1.5
        rat = c/exp
        test(f"R{r}: 7.83x{m}^1.5~={exp}", 0.95<=rat<=1.05, f"got {c:.0f}")

    print("\n" + "="*60 + "\n  TEST 8: IRRATIONAL CONSTANTS\n" + "="*60)
    phi = (1+math.sqrt(5))/2
    phi_i = phi-1
    test(f"phi={phi}", abs(phi-1.618033988749895)<1e-10)
    test(f"phi_inv={phi_i}", abs(phi_i-0.618033988749895)<1e-10)
    test("phi^2=phi+1", abs(phi**2-(phi+1))<1e-10)
    test("phi_inv=phi-1", abs(1/phi-(phi-1))<1e-10)
    test("Golden angle", abs(360/phi**2-137.508)<0.001)
    x = 1.0
    for _ in range(100): x = 1+1/x
    test(f"CF(100)={x}", abs(x-phi)<1e-14)

    print("\n" + "="*60 + "\n  TEST 9: EULER'S IDENTITY\n" + "="*60)
    e = complex(math.e)**(complex(0,math.pi))+1
    test(f"e^(i*pi)+1~=0", abs(e)<1e-14)

    return PASS, FAIL

if __name__ == "__main__":
    p, f = run()
    print(f"\n  PASSED: {p}  FAILED: {f}")
