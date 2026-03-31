"""Memory map definitions. Corrected contiguous layout."""

REGIONS = [
    {"name": "SEED", "base": 0x0, "size_kw": 3, "ring": 0},
    {"name": "SENSE", "base": 0x6000, "size_kw": 7, "ring": 1},
    {"name": "GATE", "base": 0x14000, "size_kw": 31, "ring": 2},
    {"name": "AFFECT", "base": 0x52000, "size_kw": 127, "ring": 3},
    {"name": "EXEC", "base": 0x150000, "size_kw": 8191, "ring": 4},
    {"name": "SELF", "base": 0x414e000, "size_kw": 131071, "ring": 5},
    {"name": "OBSERVER", "base": 0x4414c000, "size_kw": 524287, "ring": 6},
    {"name": "IVT", "base": 0x14414a000, "size_kw": 1, "ring": -1},
    {"name": "STACK", "base": 0x14414c000, "size_kw": 64, "ring": -1},
    {"name": "GIT_STATE", "base": 0x1441cc000, "size_kw": 64, "ring": -1},
]

TOTAL_KW = sum(r["size_kw"] for r in REGIONS[:7])  # 663,717
TOTAL_BYTES = sum(r["size_kw"] * 8192 for r in REGIONS)
