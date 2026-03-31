# Opcode Table — 51 Prime Opcodes

STANDARD: 30 (<=127) | EXTENDED: 21 (>127) | TOTAL: 51

```
Op  Mnem  R  Bus   Git cmd              Description
  2  NOP  0  ---   (tick)               No-op. 1 cycle. Clock.
  3  CL0  0  E     clone                Clone: DST<-deep_copy(SRC1)
  5  INI  0  E     init                 Init: zero ring. Cold start.
  7  ADD  1  AE    add                  Stage: STAGING[DST]<-1
 11  ADP  1  AE    add -p               Patch stage: hunk-level subset
 13  ADA  1  ALL   add -A               Stage ALL modified regs
 17  CMT  2  AE    commit               Commit: SHA<-hash(staged). HEAD++
 19  AMD  2  AE    commit --amend       Amend: rewrite last commit SHA
 23  BRN  3  B     branch               Branch: fork exec path
 29  BRD  3  B     branch -d            Delete branch: prune dead path
 31  CHK  3  BE    checkout -b          Checkout new: create+switch
 37  MRG  4  ABE   merge                Merge: converge branches
 41  SQH  4  AE    merge --squash       Squash: flatten->1 commit
 43  RBS  4  AE    rebase               Rebase: transplant commits
 47  CPK  4  A     cherry-pick          Steal 1 commit, leave no trace
 53  LOG  5  E     log                  Log: read commit history
 59  LG1  5  E     log --oneline        Compressed log
 61  DIF  5  AE    diff                 Diff: compare states
 67  BLM  5  E     blame                Blame: line attribution
 71  RST  6  E     reset --soft         Uncommit, keep stage+tree
 73  RMX  6  E     reset --mixed        Unstage, keep tree
 79  RHD  6  ALL   reset --hard         WIPE ALL. Death/rebirth.
 83  CLF  6  ALL   clean -fd            Delete untracked. Tabula rasa.
 89  STH  6  E     stash                Snapshot WIP, hide it
 97  STP  6  E     stash pop            Restore stashed state
101  PSH  7  CD    push                 Emit state to remote
103  PSF  7  ALL   push --force         Overwrite remote. No safety.
107  PSA  7  ALL   push --all           All branches to origin
109  FPR  7  CD    fetch --prune        Sync remote, delete dead refs
113  TAG  0  E     tag                  Immutable label on HEAD
127  RFL  0  E     reflog               Full HEAD movement history
131  RSN  0  CD    ---                  Resonate: FQ<-IMM*7.83Hz
137  GEO  0  CD    ---                  Geometry: GM<-(SRC1<<8)|SRC2
139  OBS  6  ALL   ---                  Observe: O[DST]<-snapshot
149  PSI  5  AE    ---                  Self-ref: M[DST]<-f(M[DST])
151  PHI  5  BE    ---                  Phi: PhiM<-integrate(signals)
157  VAL  3  B     ---                  Valence: VA+=sign(S1)*|S2|
163  PLN  4  AE    ---                  Plan: push SRC1 to exec stack
167  ATT  2  AE    ---                  Attend: DST<-softmax(S1*S2)
173  EMT  7  AC    ---                  Emit: OUTPUT[DST]<-SRC1
179  REC  0  ALL   ---                  Recurse: RD<-min(RD+1,7)
181  UNR  0  ALL   ---                  Unrecurse: RD<-max(RD-1,0)
191  INT  0  B     ---                  Interrupt: AR<-IMM
193  SLP  0  E     ---                  Sleep: SR<-HELD. Checkpoint.
197  DRM  0  AB    ---                  Dream: offline training
199  WAK  0  ALL   ---                  Wake: SR<-PRODUCING
211  ABT  0  ALL   ---                  Abort: SR<-ABORTING. P=10.
223  FRZ  0  A     ---                  Freeze: SR<-STOPPING
227  CLR  0  ALL   ---                  Clear: SR<-CLEARING
229  DIE  0  ---   ---                  Halt: graceful shutdown
233  IRR  0  ---   ---                  Next phi-inv digit. NEVER HALTS.
```

ALL prime. Unique mnemonics. Unique factorization guaranteed.
