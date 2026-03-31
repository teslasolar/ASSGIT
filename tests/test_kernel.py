#!/usr/bin/env python3
"""ASS-OS GIT IRRATIONAL MERSENNE KERNEL — FULL TEST SUITE
155 tests across 13 categories. Requires: sympy"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_primes import run as run_primes
from test_memory import run as run_memory
from test_constants import run as run_constants
from test_workflow import run as run_workflow

total_pass = total_fail = 0

for runner in [run_primes, run_memory, run_constants, run_workflow]:
    p, f = runner()
    total_pass += p
    total_fail += f

print("\n" + "="*60)
print(f"  PASSED: {total_pass}")
print(f"  FAILED: {total_fail}")
print(f"  TOTAL:  {total_pass + total_fail}")
print("="*60)

sys.exit(0 if total_fail == 0 else 1)
