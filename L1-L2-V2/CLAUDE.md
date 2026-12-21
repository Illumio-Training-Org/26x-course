# L1-L2-V2 - course memory

`! 26.x L1-L2 V2` (slug `26x-l1-l2-v2`): the simpler L1/L2 lab for people new to Illumio.
Built 2026-12-21 from `../L1-L2` (V1, `! 26.x L1-L2`, id 3luowq2xlc4f, which stays as it is).
**Read `../L1-L2/CLAUDE.md` for every live-tested fact.** The faults, timings, log lines and
Console paths in V2 are all taken from it.

## Rules (from Nathan)
- **This is THE L1/L2 lab from 2026-12-21.** All edits and pushes happen here (track id 8shiw5fxw5rl).
  `../L1-L2` (V1) is FROZEN: don't edit, push or commit it without Nathan's specific instruction.
  Reading it for tested facts is fine.
- Same rules as V1: OneDrive is READ-ONLY; edit here → `instruqt track push` → commit and push
  26x-course (skip .DS_Store); class is online (no pair work).
- Ignore `! 26.x L1 & L2` (slug 26x-l1l2, id ww60zr7x2eiz, someone else's copy of V1).

## Brief (Nathan, 2026-12-21)
Too complicated → much simpler and smaller. **2 VMs. No Support Pages. No policy labs.** Easier
to run and follow: brand-new people, possibly no earlier Illumio training. Still 2 x 4 h (may
become 4 h only): Day 1 = L1, Day 2 = L2.

## Design decisions (Claude, 2026-12-21, for Nathan to confirm)
- VM names kept as `lnx-01` and `win-01` so the tested scenario code runs unchanged.
- **Crystal KEPT (Nathan 12-21)**: simulated datacenter as in V1, with `disable-all-rulesets`
  (simulated policies off + provisioned) and the Crystal teardown in both cleanup scripts. The
  lab-access ruleset is NOT created (V2 never enforces). Lab text explains the simulated
  workloads in Day 1 Part 1 and tells learners to search for their own two.
- One pairing profile `Support-Lab` (Idle; App support, Env Production, Loc lab), no Role labels.
  Both workloads then go to Visibility Only together (bulk Enforcement menu).
- Install fault started by the learner (`scenario start install`), not at boot, so Day 2's
  fresh lab pairs cleanly.
- Tickets renumbered: V1 T2→T1, T3→T2, T4→T3, T5→T4, T7→T5 (now INC-2001..2005). V1 T1 (labels)
  and T6 (enforcement mode) dropped as policy content. HAR exercise + Policy Check are IN Day 1 Part 5 step 6 (Nathan 12-21:
  "need HAR files in L1, Policy Check is fine"), on lnx-01 -> win-01 3389 TCP.
- Checks are `scenario check <name>` (no notes/Resolved). CASE notes go in the learner's own
  document; each ticket ends with a CASE prompt.
- Day 1 Part 6 (DNS, stopped VEN) moved from win-02 to win-01.

## Not tested yet
Everything on a live lab. In particular: `check-setup`, the bulk Enforcement change for two
workloads, the T2 adapter outage on win-01 (the only Windows VM: its tab drops ~10 min), and
which Crystal labels already exist (the text says create any missing), and the exact Policy Check
  Result wording for lnx-01 -> win-01 with no learner rules (the text doesn't quote it).
