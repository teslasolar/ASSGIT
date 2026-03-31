# T30 — Mersenne Prime Ring Structure

```
R  p   Mk=2^p-1       Regs    Git       d=     Freq Hz
-------------------------------------------------------
R0  2            3        3  init      d=0       40.7
R1  3            7        7  add       d=1      145.0
R2  5           31       31  commit    d=2     1351.5
R3  7          127      127  branch    d=3    11206.4
R4 13        8,191    8,191  merge     d=4      5.80M
R5 17      131,071  131,071  log       d=5    371.55M
R6 19      524,287  524,287  reset     d=6      2.97G
R7 31 2,147,483,647      ALL  push      d=7       inf
-------------------------------------------------------
TOTAL REGS: 663,717
```

R7 uses ALL other ring regs simultaneously. No own storage.
Ladder has no top. Next: M9=2^61-1=2,305,843,009,213,693,951

## Dimensional Stack

```
d=0 POINT    R0 init     A repo exists
d=1 LINE     R1 add      Files tracked/untracked
d=2 PLANE    R2 commit   Routes visible. SHA locked.
d=3 SOLID    R3 branch   Forks. Divergence. 7 faces.
d=4 HYPER    R4 merge    Time. Convergence. Conflicts.
d=5 PENTER   R5 log      Observer reviews history.
d=6 HEXER    R6 reset    Death/rebirth. State wipe.
d=7 HEPTER   R7 push     Emit to origin. Universe.
d=inf COLLAPSE R-inf init  LOOP. All dims fold to d=0.
```
