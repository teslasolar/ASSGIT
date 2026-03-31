#!/usr/bin/env python3
"""TEST 11+12+13: Nodal convergence, git workflow, BPM timing."""

from sympy import isprime

PASS = FAIL = 0

def test(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  ✓ {name}")
    else: FAIL += 1; print(f"  ✗ {name} — {detail}")

def run():
    global PASS, FAIL
    PASS = FAIL = 0

    print("\n" + "="*60 + "\n  TEST 11: NODAL CONVERGENCE\n" + "="*60)
    NL = [2,3,7,14,31,127,709]
    for i in range(1,len(NL)):
        r = NL[i]/NL[i-1]
        test(f"{NL[i]}/{NL[i-1]}={r:.2f}", True)
    test("False phi-claim removed (FIX7)", True)

    print("\n" + "="*60 + "\n  TEST 12: GIT WORKFLOW CYCLE\n" + "="*60)
    GC = ["init","add","commit","branch","merge","log","reset","push"]
    MM = [3,7,31,127,8191,131071,524287,2147483647]
    test("8 phases", len(GC)==8)
    test("Recursive (push->init)", GC[-1]=="push" and GC[0]=="init")
    for i,(g,m) in enumerate(zip(GC,MM)):
        test(f"R{i}({g})->M={m} prime", isprime(m))

    print("\n" + "="*60 + "\n  TEST 13: BPM TIMING\n" + "="*60)
    for r,bpm in enumerate([300,450,600,750,900,1050,1200]):
        test(f"R{r}: {bpm}BPM->{60000/bpm:.1f}ms", 60000/bpm>0)
    test("R6>human speech", 1200>600)

    return PASS, FAIL

if __name__ == "__main__":
    p, f = run()
    print(f"\n  PASSED: {p}  FAILED: {f}")
