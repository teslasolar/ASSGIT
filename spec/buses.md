# Bus Protocols

```
Bus  Type     Mode        Width  Latency   Purpose
A    Tensor   P2P sync    64b    1-10cy    Compute. Arithmetic. Every ALU op.
B    Gradient Bcast async 32b    100-1Kcy  Loss signal. VAL, PHI, INT.
C    Photonic P2P/bcast   c      varies    Inter-ring harmonic. RSN, GEO, EMT.
D    EM Field Bcast inst  pT     0cy       Clock. Phase-lock. Sync all rings.
E    State    Random      var    1-100+cy  Persistent. All git ops. SHA.
```

## Git ops -> Bus mapping

```
init/add/commit/log -> E
branch/merge        -> A,B,E
reset --hard        -> ALL
push/push --force   -> C,D (+ALL if --force)
```
