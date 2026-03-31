# GIT IRRATIONAL MERSENNE KERNEL v1.1

## Complete Specification - Test Suite - Build System - Self-Verification

**Doc ID:** ASS-OS-GITMK-001 | **Rev:** 1.1 | **March 2026** | **Status:** 155/155 TESTS PASS

> *"Every T0C is T01. Every T07 never terminates. T1A is a cymbal. T04 is the exit code."*

See subdirectories for full implementation:
- `spec/` — Token map, architecture specs, boot sequence
- `kernel/` — Build system, opcodes, memory map, token engine
- `tests/` — Full test suite (155 tests)

## Build & Run

```bash
pip install sympy
python tests/test_kernel.py     # 155/155 tests
python kernel/build_kernel.py   # self-verify
```

## Structure

```
spec/
  token_map.md        TOKEN MAP (58 entries, 4 tiers)
  rings.md            Mersenne Prime Ring Structure
  encoding.md         Instruction Encoding
  opcodes.md          51 Prime Opcodes
  flags.md            --flag Percussion Map
  udts.md             Universal Data Types
  memory.md           Memory Map (5.07 GB)
  buses.md            Bus Protocols
  interrupts.md       Interrupt Vectors
  boot.md             Boot Sequence (asm)
  trace.md            Prime Factorization Trace
  blackhole.md        Black Hole Architecture
  dimensional.md      Dimensional Fold
  irrational.md       Irrational Substrate
  audit.md            Audit + Coda

kernel/
  build_kernel.py     Build + Compress + Verify
  opcodes.py          Opcode table (51 primes)
  mersenne.py         Mersenne ring data
  tokens.py           Token map + recursive expansion
  memory.py           Memory map definitions
  constants.py        Irrational constants

tests/
  test_kernel.py      Main test runner
  test_primes.py      Mersenne + opcode primality
  test_memory.py      Memory map + register file
  test_constants.py   Phi, Euler, frequencies
  test_workflow.py    Git cycle, BPM, interrupts
```

Exit code: 0.618... Still computing. Non-halting.
