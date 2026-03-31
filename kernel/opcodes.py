"""51 prime opcodes for ASS-OS Mersenne Kernel."""

OPCODES = {
    2: ("NOP", 0, "---"), 3: ("CL0", 0, "E"), 5: ("INI", 0, "E"),
    7: ("ADD", 1, "AE"), 11: ("ADP", 1, "AE"), 13: ("ADA", 1, "ALL"),
    17: ("CMT", 2, "AE"), 19: ("AMD", 2, "AE"), 23: ("BRN", 3, "B"),
    29: ("BRD", 3, "B"), 31: ("CHK", 3, "BE"), 37: ("MRG", 4, "ABE"),
    41: ("SQH", 4, "AE"), 43: ("RBS", 4, "AE"), 47: ("CPK", 4, "A"),
    53: ("LOG", 5, "E"), 59: ("LG1", 5, "E"), 61: ("DIF", 5, "AE"),
    67: ("BLM", 5, "E"), 71: ("RST", 6, "E"), 73: ("RMX", 6, "E"),
    79: ("RHD", 6, "ALL"), 83: ("CLF", 6, "ALL"), 89: ("STH", 6, "E"),
    97: ("STP", 6, "E"), 101: ("PSH", 7, "CD"), 103: ("PSF", 7, "ALL"),
    107: ("PSA", 7, "ALL"), 109: ("FPR", 7, "CD"), 113: ("TAG", 0, "E"),
    127: ("RFL", 0, "E"), 131: ("RSN", 0, "CD"), 137: ("GEO", 0, "CD"),
    139: ("OBS", 6, "ALL"), 149: ("PSI", 5, "AE"), 151: ("PHI", 5, "BE"),
    157: ("VAL", 3, "B"), 163: ("PLN", 4, "AE"), 167: ("ATT", 2, "AE"),
    173: ("EMT", 7, "AC"), 179: ("REC", 0, "ALL"), 181: ("UNR", 0, "ALL"),
    191: ("INT", 0, "B"), 193: ("SLP", 0, "E"), 197: ("DRM", 0, "AB"),
    199: ("WAK", 0, "ALL"), 211: ("ABT", 0, "ALL"), 223: ("FRZ", 0, "A"),
    227: ("CLR", 0, "ALL"), 229: ("DIE", 0, "---"), 233: ("IRR", 0, "---"),
}

STANDARD_COUNT = sum(1 for op in OPCODES if op <= 127)
EXTENDED_COUNT = sum(1 for op in OPCODES if op > 127)
TOTAL_COUNT = len(OPCODES)
