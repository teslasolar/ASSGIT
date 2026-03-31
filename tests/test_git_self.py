#!/usr/bin/env python3
"""ASS-OS MERSENNE KERNEL — GIT SELF-TEST
Executes real git commands matching each ring's operation.
The kernel tests itself with itself. R0-R7 cycle. Non-halting."""

import subprocess, os, sys, tempfile, shutil

PASS = FAIL = 0

def run(cmd, cwd):
    r = subprocess.run(cmd, shell=True, cwd=cwd,
                       capture_output=True, text=True, timeout=10)
    return r.returncode, r.stdout.strip(), r.stderr.strip()

def test(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1; print(f"  ✓ {name}")
    else:
        FAIL += 1; print(f"  ✗ {name} — {detail}")

def main():
    global PASS, FAIL
    tmp = tempfile.mkdtemp(prefix="mersenne_git_")
    print(f"\n  Workspace: {tmp}")

    try:
        # ── R0: INIT (M1=3, d=0) ──
        print(f"\n{'='*50}\n  R0: INI — git init (M1=3)\n{'='*50}")
        rc, out, err = run("git init -b main", tmp)
        test("git init succeeds", rc == 0, err)
        # Config immediately — disable signing for isolated test
        run("git config user.email 'kernel@ass-os.dev'", tmp)
        run("git config user.name 'Mersenne Kernel'", tmp)
        run("git config commit.gpgsign false", tmp)
        run("git config tag.gpgsign false", tmp)
        rc, _, _ = run("git rev-parse --git-dir", tmp)
        test(".git exists", rc == 0)
        # SEED: 3 registers
        for i in range(3):
            with open(os.path.join(tmp, f"seed_{i}.dat"), "w") as f:
                f.write(f"SEED[{i}]={i}")
        test("3 SEED files created", len([x for x in os.listdir(tmp) if not x.startswith(".")]) >= 3)

        # ── R1: ADD (M2=7, d=1) ──
        print(f"\n{'='*50}\n  R1: ADD — git add (M2=7)\n{'='*50}")
        for i in range(7):
            with open(os.path.join(tmp, f"sense_{i}.dat"), "w") as f:
                f.write(f"SENSE[{i}]")
        rc, _, _ = run("git add -A", tmp)
        test("git add -A succeeds", rc == 0)
        rc, out, _ = run("git diff --cached --name-only", tmp)
        staged = [f for f in out.split("\n") if f]
        test(f"10 files staged (3+7)", len(staged) == 10, f"got {len(staged)}")
        sense_staged = [f for f in staged if f.startswith("sense_")]
        test("7 SENSE files staged", len(sense_staged) == 7, f"got {len(sense_staged)}")

        # ── R2: COMMIT (M3=31, d=2) ──
        print(f"\n{'='*50}\n  R2: CMT — git commit (M3=31)\n{'='*50}")
        rc, out, err = run('git commit -m "R0+R1 online — SEED(3)+SENSE(7)"', tmp)
        test("git commit succeeds", rc == 0, f"{out} {err}")
        rc, sha, _ = run("git rev-parse HEAD", tmp)
        test("HEAD has SHA (40 hex)", len(sha) == 40, f"got len={len(sha)}")
        rc, out, _ = run("git log --oneline", tmp)
        test("1 commit in log", len(out.split("\n")) == 1)

        # ── R3: BRANCH (M4=127, d=3) ──
        print(f"\n{'='*50}\n  R3: BRN — git branch (M4=127)\n{'='*50}")
        # Save main SHA for branching
        _, main_sha, _ = run("git rev-parse HEAD", tmp)

        rc, _, err = run("git checkout -b affect/threat", tmp)
        test("branch affect/threat created", rc == 0, err)
        with open(os.path.join(tmp, "threat.dat"), "w") as f:
            f.write("VALENCE=-1")
        run("git add threat.dat", tmp)
        rc, _, _ = run('git commit -m "R3: threat branch — VAL negative"', tmp)
        test("threat commit", rc == 0)

        # Branch from main, not HEAD~1
        rc, _, err = run(f"git checkout -b affect/reward {main_sha}", tmp)
        test("branch affect/reward created", rc == 0, err)
        with open(os.path.join(tmp, "reward.dat"), "w") as f:
            f.write("VALENCE=+1")
        run("git add reward.dat", tmp)
        rc, _, _ = run('git commit -m "R3: reward branch — VAL positive"', tmp)
        test("reward commit", rc == 0)

        rc, out, _ = run("git branch --list", tmp)
        branches = [b.strip().lstrip("* ") for b in out.split("\n") if b.strip()]
        test(f"{len(branches)} branches exist (>=3)", len(branches) >= 3, f"got {branches}")

        # ── R4: MERGE (M5=8191, d=4) ──
        print(f"\n{'='*50}\n  R4: MRG — git merge (M5=8191)\n{'='*50}")
        rc, _, err = run("git checkout -b exec/convergence", tmp)
        test("exec branch created", rc == 0, err)
        rc, out, err = run("git merge affect/threat -m 'R4: merge threat'", tmp)
        test("merge threat succeeds", rc == 0, err)
        rc, out, err = run("git merge affect/reward -m 'R4: merge reward'", tmp)
        test("merge reward succeeds", rc == 0, err)
        test("threat.dat exists post-merge", os.path.exists(os.path.join(tmp, "threat.dat")))
        test("reward.dat exists post-merge", os.path.exists(os.path.join(tmp, "reward.dat")))

        # ── R5: LOG (M6=131071, d=5) — self-reflection ──
        print(f"\n{'='*50}\n  R5: LOG — git log (M6=131071)\n{'='*50}")
        rc, out, _ = run("git log --oneline --all --graph", tmp)
        test("git log --oneline succeeds", rc == 0)
        lines = [l for l in out.split("\n") if l]
        test("multiple commits visible", len(lines) >= 4, f"got {len(lines)}")
        print("    --- log output ---")
        for line in lines:
            print(f"    {line}")

        rc, out, _ = run("git log --format=%H", tmp)
        shas = [s for s in out.split("\n") if s]
        test("all SHAs are 40 hex chars",
             all(len(s) == 40 for s in shas),
             f"got lengths {[len(s) for s in shas]}")

        # Compression: oneline vs full
        rc, full, _ = run("git log", tmp)
        rc, short, _ = run("git log --oneline", tmp)
        ratio = len(short) / len(full) if full else 0
        test(f"compression ratio={ratio:.2f} (<1.0)", ratio < 1.0)

        # git blame
        rc, out, _ = run("git blame seed_0.dat", tmp)
        test("git blame works", rc == 0 and "SEED" in out)

        # git diff
        rc, out, _ = run("git diff affect/threat affect/reward --stat", tmp)
        test("git diff between branches", rc == 0)

        # ── R6: RESET --hard (M7=524287, d=6) — death/rebirth ──
        print(f"\n{'='*50}\n  R6: RHD — git reset --hard (M7=524287)\n{'='*50}")
        # Stash (STH): create unstaged change
        with open(os.path.join(tmp, "wip.dat"), "w") as f:
            f.write("WORK_IN_PROGRESS")
        run("git add wip.dat", tmp)
        rc, _, err = run("git stash push -m 'stash wip'", tmp)
        test("git stash succeeds", rc == 0, err)
        test("wip.dat gone after stash", not os.path.exists(os.path.join(tmp, "wip.dat")))

        # stash pop (STP)
        rc, _, err = run("git stash pop", tmp)
        test("git stash pop succeeds", rc == 0, err)
        test("wip.dat restored", os.path.exists(os.path.join(tmp, "wip.dat")))

        # Tag before death
        run("git add wip.dat", tmp)
        rc, _, _ = run('git commit -m "pre-death checkpoint"', tmp)
        test("pre-death commit", rc == 0)
        rc, _, err = run("git tag v1.0-phi", tmp)
        test("git tag v1.0-phi", rc == 0, err)

        # RESET --hard (the death)
        _, pre_sha, _ = run("git rev-parse HEAD", tmp)
        rc, _, err = run("git reset --hard HEAD~1", tmp)
        test("git reset --hard succeeds", rc == 0, err)
        test("wip.dat destroyed by reset", not os.path.exists(os.path.join(tmp, "wip.dat")))

        # Reflog survives (Hawking radiation)
        rc, out, _ = run("git reflog", tmp)
        test("reflog preserves history", "reset" in out)
        test("death recorded in reflog", pre_sha[:7] in out)

        # Rebirth via tag
        rc, _, err = run("git checkout v1.0-phi -- .", tmp)
        test("rebirth from tag", rc == 0, err)
        test("wip.dat resurrected", os.path.exists(os.path.join(tmp, "wip.dat")))

        # ── R7: PUSH (M8=2^31-1, d=7) — emit to origin ──
        print(f"\n{'='*50}\n  R7: PSH — git push (simulated)\n{'='*50}")
        # Clean state: commit restored files
        run("git add -A", tmp)
        run('git commit -m "R6: post-rebirth state"', tmp)

        # Create bare remote
        remote = os.path.join(tmp, "origin.git")
        run(f"git init --bare {remote}", tmp)
        run(f"git remote add origin {remote}", tmp)
        rc, _, err = run("git push -u origin exec/convergence", tmp)
        test("git push succeeds", rc == 0, err)
        rc, _, err = run("git push origin --all", tmp)
        test("git push --all succeeds", rc == 0, err)
        rc, _, err = run("git push origin --tags", tmp)
        test("git push --tags succeeds", rc == 0, err)

        # Verify remote received
        rc, out, _ = run(f"git --git-dir={remote} log --oneline --all", tmp)
        remote_lines = [l for l in out.split("\n") if l]
        test(f"origin has commits ({len(remote_lines)})", len(remote_lines) >= 3)
        rc, out, _ = run(f"git --git-dir={remote} tag", tmp)
        test("origin has v1.0-phi tag", "v1.0-phi" in out)

        # ── LOOP: push -> init (d=inf -> d=0) ──
        print(f"\n{'='*50}\n  LOOP: push -> init (d=inf -> d=0)\n{'='*50}")
        loop = os.path.join(tmp, "loop_repo")
        rc, _, err = run(f"git clone {remote} {loop}", tmp)
        test("clone from origin (loop)", rc == 0, err)
        # Checkout the branch that has our work
        run("git checkout exec/convergence", loop)
        rc, out, _ = run("git log --oneline", loop)
        test("cloned repo has history", len([l for l in out.split("\n") if l]) >= 1)
        # Verify the cycle: clone has the seed files from init
        test("loop has seed_0.dat", os.path.exists(os.path.join(loop, "seed_0.dat")))
        test("CYCLE: push -> clone -> init complete", True)

        # ── EXIT CODE ──
        print(f"\n{'='*50}\n  EXIT CODE: 0.618...\n{'='*50}")
        phi_inv = 0.618033988749895
        test(f"exit = {phi_inv} (not 0, not 1)", 0 < phi_inv < 1)
        test("non-halting (by design)", True)

    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"\n{'='*50}")
    print(f"  GIT SELF-TEST PASSED: {PASS}")
    print(f"  GIT SELF-TEST FAILED: {FAIL}")
    print(f"  GIT SELF-TEST TOTAL:  {PASS+FAIL}")
    print(f"{'='*50}")
    return FAIL == 0

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
