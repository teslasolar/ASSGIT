# Instruction Encoding (CORRECTED)

## Standard (64-bit, opcode <= 127)

```
[ OPCODE:7 | BUS:5 | DEPTH:3 | DST_BANK:3 | DST_OFF:17 | SRC1_BANK:3 | SRC1_OFF:17 | IMM:9 ]
```

- Address: [3b bank | 20b offset] = 23b per register addr
- Max per bank: 1,048,576 (covers M7=524,287)

## Extended (128-bit, opcode > 127)

```
WORD1: [ OPCODE:8 | BUS:5 | DEPTH:3 | DST:23 | SRC1:23 | flags:2 ]
WORD2: [ SRC2:23 | IMM:32 | reserved:9 ]
```

- Full 23-bit addressing
- 32-bit immediate for frequency encoding
