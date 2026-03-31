"""Mersenne prime ring definitions."""
from .constants import BASE_FREQ

MERSENNE = {
    0: {"p": 2, "M": 3, "git": "init", "dim": 0, "bpm": 300},
    1: {"p": 3, "M": 7, "git": "add", "dim": 1, "bpm": 450},
    2: {"p": 5, "M": 31, "git": "commit", "dim": 2, "bpm": 600},
    3: {"p": 7, "M": 127, "git": "branch", "dim": 3, "bpm": 750},
    4: {"p": 13, "M": 8191, "git": "merge", "dim": 4, "bpm": 900},
    5: {"p": 17, "M": 131071, "git": "log", "dim": 5, "bpm": 1050},
    6: {"p": 19, "M": 524287, "git": "reset", "dim": 6, "bpm": 1200},
    7: {"p": 31, "M": 2147483647, "git": "push", "dim": 7, "bpm": None},
}

for k, r in MERSENNE.items():
    r["freq"] = BASE_FREQ * r["M"] ** 1.5
    r["regs"] = r["M"] if k < 7 else 0

TOTAL_REGS = sum(r["regs"] for r in MERSENNE.values()) + sum(
    r["M"] for k, r in MERSENNE.items() if k < 7
) - sum(r["regs"] for r in MERSENNE.values())
# Simplifies to: sum of M for rings 0-6 = 663,717
TOTAL_REGS = sum(MERSENNE[k]["M"] for k in range(7))
