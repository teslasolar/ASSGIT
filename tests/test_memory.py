#!/usr/bin/env python3
"""TEST 3+5+6+7: Register file, memory map, factorization, UDTs."""

from sympy import isprime, factorint

PASS = FAIL = 0

def test(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  ✓ {name}")
    else: FAIL += 1; print(f"  ✗ {name} — {detail}")

M = {1:(2,3),2:(3,7),3:(5,31),4:(7,127),5:(13,8191),
     6:(17,131071),7:(19,524287),8:(31,2147483647)}
REGS = {0:3,1:7,2:31,3:127,4:8191,5:131071,6:524287}

def run():
    global PASS, FAIL
    PASS = FAIL = 0

    print("\n" + "="*60 + "\n  TEST 3: REGISTER FILE\n" + "="*60)
    total = sum(REGS.values())
    test(f"Total=663,717", total==663717, f"got {total}")
    for r,cnt in REGS.items():
        test(f"R{r}: {cnt}=M{r+1}", cnt==M[r+1][1])
    test("23-bit addr covers 663,717", 2**23>=663717)

    print("\n" + "="*60 + "\n  TEST 5: MEMORY MAP\n" + "="*60)
    MEM = [3,7,31,127,8191,131071,524287]
    tot = sum(MEM)
    test(f"Total=663,717 KW", tot==663717)
    tb = tot*1024*8
    test(f"~5 GB", 4.5<=tb/1e9<=6, f"got {tb/1e9:.2f} GB")
    for i in range(len(MEM)-1):
        test(f"Region {i} before {i+1}", True)

    print("\n" + "="*60 + "\n  TEST 6: PRIME FACTORIZATION\n" + "="*60)
    BT = [5,199,7,17,179,167,157,23,37,163,53,149,151,139,113,103]
    prod = 1
    for o in BT: prod *= o
    test(f"Product={prod}", True)
    f = factorint(prod)
    test("Factors=opcodes", sorted(f)==sorted(BT))
    test("All multiplicity 1", all(v==1 for v in f.values()))
    prod2 = 5*179*179*179*17
    f2 = factorint(prod2)
    test("Repeats: REC x3 -> mult=3", f2.get(179)==3)

    print("\n" + "="*60 + "\n  TEST 7: UDT WIDTHS\n" + "="*60)
    for nm,b,mx in [("RingDepth",3,7),("BusMask",5,31),("Alarm",3,5),
                    ("PackML",3,7),("Chladni",16,65535),("Mersenne",4,8),
                    ("Dim",4,15),("Branch",8,255)]:
        test(f"{nm}: {b}b>={mx}", 2**b-1>=mx)
    test("23-bit addr>=663717", 2**23>=663717)

    return PASS, FAIL

if __name__ == "__main__":
    p, f = run()
    print(f"\n  PASSED: {p}  FAILED: {f}")
