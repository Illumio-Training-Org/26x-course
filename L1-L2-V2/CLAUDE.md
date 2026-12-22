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

## Status: STARTING POINT (Nathan, 2026-12-21)
V2 as pushed on 12-21 (commit 71fc9f4) is a **starting point**, not final. It was built from the 12-21
baseline of the Structure sheet + decks. The author is changing both on 12-21. Once Nathan accepts the
review, V2 gets changed to match. Workflow: run `../../source-snapshots/compare-sources.sh --save`,
log the changes in `source-snapshots/L1-L2 source change log.md` (sources only), then list the lab changes
each source change implies for Nathan to approve, then edit V2.

## Brief (Nathan, 2026-12-21)
Simpler, smaller, for people new to Illumio. 2 VMs, no Support Pages. Still 2 x 4 h (may become 4 h):
Day 1 = L1, Day 2 = L2. Later the same day:
- **Keep Crystal.** **HAR files in L1.** Policy Check is fine.
- **Match the Structure sheet ("L1 L2" tab):** 3 labs on Day 1 and 2 on Day 2, named from the
  **Block** column: Day 1 PLAN Sprint 1 / Onboarding: Workloads & VEN States / VEN Troubleshooting &
  Tampering; Day 2 PLAN Sprint 1 / Logs & Support Reports.
- **ONE challenge with sections (Nathan, 2026-12-21, later):** `01-lab` "Illumio L1/L2 Lab" holds all five
  blocks as sections (📘 L1 - ..., 📗 L2 - ...), then `02-close-lab`. NOT one challenge per block.
- **Minimal explanation:** concepts are taught in the slides. Lab text = steps only.
- **Policy:** "remove the datacenter stuff" = no Troubleshooting - Datacenter Policy lab. PLAN Sprint 1
  KEEPS the Deny policy + Selective + RDP test (Day 2 adds Full and the wrong-label ticket).

## Design decisions (Claude, 2026-12-21)
- `linux-vm` = Web, `windows-vm` = db (V1 profiles `Support-Web` / `Support-DB`, V1 labels, V1 policy).
  `setup-linux-vm` runs `app-check`: windows-vm TCP 22 every 30 s and TCP 3389 every 60 s
  (/var/log/app-check.log), for the Map and the RDP test.
- Crystal + `disable-all-rulesets` + the `Instruqt Lab Access` ruleset (TCP 15778-15779) restored from V1.
  Full is on **windows-vm** (Day 2), so the linux-vm tickets' SSH is never blocked.
- Tickets: `install` (INC-1001, Day 1 lab 3: unpairs linux-vm first, as V1 T7 did, then V1's
  libnfnetlink fault; check needs a support report), `T1` INC-2001 wrong labels on windows-vm (V1 T1 code),
  `T2` INC-2002 blackhole (V1 T2), `T3` INC-2003 clock (V1 T4), `T4` INC-2004 stopped VEN (V1 T5).
  Dropped: V1 T3 adapter outage, T6 mode, T7 layered case. DNS = guided exercise on windows-vm (Day 2 lab 5).
- Checks are `scenario check <name>`; CASE notes go in the learner's own document.
- 2026-12-21 bug found + fixed before the restructure push: the first V2 push had `else` without a colon
  in l1l2-api (Python syntax error). All embedded Python blocks are now compile-tested before a push.

## Not tested yet
Everything on a live lab. In particular: `scenario start install` on a PAIRED linux-vm (unpair saved,
then the fault), `T1` on windows-vm (does RDP open within a few minutes of the relabel?), windows-vm in Full
(tab and TCP 22), app-check traffic on the Map, and Policy Check with linux-vm as source.
