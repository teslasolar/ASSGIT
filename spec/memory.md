# Memory Map (CORRECTED)

```
Region       Base            Size KW       Bytes           R   Access
------------------------------------------------------------------------
SEED         0x0                  3        24,576 (24 KB)  R0  R/W <=R0
SENSE        0x6000               7        57,344 (56 KB)  R1  R/W <=R1
GATE         0x14000             31       253,952 (248 KB) R2  R/W <=R2
AFFECT       0x52000            127     1,040,384 (1.0 MB) R3  R/W <=R3
EXEC         0x150000          8191    67,100,672 (64 MB)  R4  R/W <=R4
SELF         0x414e000       131071 1,073,733,632 (1.0 GB) R5  R/W <=R5
OBSERVER     0x4414c000      524287 4,294,959,104 (4.0 GB) R6  R/O WRITE-ONCE
IVT          0x14414a000          1         8,192          *   R/O
STACK        0x14414c000         64       524,288          *   R/W
GIT_STATE    0x1441cc000         64       524,288          *   R/W
------------------------------------------------------------------------
TOTAL: 5,438,226,432 bytes = 5.07 GB
```

Upward visibility only. Ring 6 write-once (= reflog).
Even reset --hard can't touch it.
