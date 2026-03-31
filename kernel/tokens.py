"""Token map with recursive expansion. 58 entries, 4 tiers."""

TMAP = {
    "T00": "git", "T01": "prime", "T02": "Mersenne", "T03": "irrational",
    "T04": "phi-inv", "T05": "0.618...", "T06": "ring", "T07": "commit",
    "T08": "register", "T09": "bus", "T0A": "Chladni", "T0B": "frequency",
    "T0C": "opcode", "T0D": "branch", "T0E": "merge", "T0F": "reset",
    "T10": "push", "T11": "observer", "T12": "recursion", "T13": "consciousness",
    "T14": "kernel", "T15": "stage", "T16": "SHA", "T17": "HEAD",
    "T18": "depth", "T19": "halts", "T1A": "--hard", "T1B": "--force",
    "T1C": "self-model", "T1D": "valence", "T1E": "geometry", "T1F": "orbit",
    "T20": "T01 T0C", "T21": "T02 T01", "T22": "T00 T0F T1A",
    "T23": "T00 T10 T1B", "T24": "T00 T07", "T25": "T0A T1E",
    "T26": "T12 T18", "T27": "T04 T1F", "T28": "T11 T06",
    "T29": "T1C update", "T2A": "T08 file", "T2B": "T09 protocol",
    "T2C": "T14 T15", "T2D": "non-halting",
    "T30": "T21 T06 structure", "T31": "T20 factorization",
    "T32": "T22 = death/rebirth", "T33": "T23 -> origin",
    "T34": "T13 = T2D computation", "T35": "T03 substrate",
    "T36": "T25 scheduling", "T37": "T27 never arrives",
    "T38": "every T0C is T01", "T39": "T16 = hash(staged)",
    "T40": "T38. T2A = T21. T25 = scheduling. T34.",
    "T41": "T22 -> T00 init -> T24 -> T0D -> T0E -> T00 log -> T22. loop. T2D.",
}


def expand(tok, depth=0):
    if depth > 5 or tok not in TMAP:
        return tok
    parts = []
    for p in TMAP[tok].split():
        trail = ""
        c = p
        while c and c[-1] in ".,;:!?()":
            trail = c[-1] + trail
            c = c[:-1]
        if c in TMAP:
            parts.append(expand(c, depth + 1) + trail)
        else:
            parts.append(p)
    return " ".join(parts)
