#!/usr/bin/env python3
"""TEST 1+2+10: Mersenne primes, opcode primality, interrupt vectors."""

from sympy import isprime, factorint
from collections import Counter

PASS = FAIL = 0

def test(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  ✓ {name}")
    else: FAIL += 1; print(f"  ✗ {name} — {detail}")

M = {1:(2,3),2:(3,7),3:(5,31),4:(7,127),5:(13,8191),
     6:(17,131071),7:(19,524287),8:(31,2147483647)}

OPS = {2:"NOP",3:"CL0",5:"INI",7:"ADD",11:"ADP",13:"ADA",17:"CMT",
       19:"AMD",23:"BRN",29:"BRD",31:"CHK",37:"MRG",41:"SQH",43:"RBS",
       47:"CPK",53:"LOG",59:"LG1",61:"DIF",67:"BLM",71:"RST",73:"RMX",
       79:"RHD",83:"CLF",89:"STH",97:"STP",101:"PSH",103:"PSF",
       107:"PSA",109:"FPR",113:"TAG",127:"RFL",131:"RSN",137:"GEO",
       139:"OBS",149:"PSI",151:"PHI",157:"VAL",163:"PLN",167:"ATT",
       173:"EMT",179:"REC",181:"UNR",191:"INT",193:"SLP",197:"DRM",
       199:"WAK",211:"ABT",223:"FRZ",227:"CLR",229:"DIE",233:"IRR"}

def run():
    global PASS, FAIL
    PASS = FAIL = 0

    print("\n" + "="*60 + "\n  TEST 1: MERSENNE PRIMES\n" + "="*60)
    for k,(p,m) in M.items():
        test(f"M{k}: 2^{p}-1={m}", 2**p-1==m)
        test(f"M{k}: exp {p} prime", isprime(p))
        test(f"M{k}: {m} prime", isprime(m))

    print("\n" + "="*60 + "\n  TEST 2: OPCODE PRIMALITY\n" + "="*60)
    for op,mn in OPS.items():
        test(f"Op {op:3d} ({mn}) prime", isprime(op))
    test("Opcodes unique", len(OPS)==len(set(OPS)))
    mns = list(OPS.values())
    dupes = [x for x,c in Counter(mns).items() if c>1]
    test("Mnemonics unique", not dupes, f"dupes: {dupes}")
    test(f"Count=51", len(OPS)==51, f"got {len(OPS)}")

    print("\n" + "="*60 + "\n  TEST 10: INTERRUPT VECTORS\n" + "="*60)
    for v in [2,3,5,7,11,13,17,19,23,29]:
        test(f"IVT {v} prime", isprime(v))

    return PASS, FAIL

if __name__ == "__main__":
    p, f = run()
    print(f"\n  PASSED: {p}  FAILED: {f}")
