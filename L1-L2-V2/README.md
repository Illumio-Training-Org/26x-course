# L1-L2-V2 - `! 26.x L1-L2 V2`

A simpler, smaller version of `! 26.x L1-L2` (which I kept unchanged, in `../L1-L2`). I built it
on 2026-12-21 after feedback that V1 was too complicated. The audience is now **people who are
brand new to Illumio** and may not have taken any earlier training.

It is still Day 1 = L1 (4 hours) and Day 2 = L2 (4 hours), each on a fresh lab.

## What changed from V1

| | V1 | V2 |
|---|---|---|
| VMs | 4 (lnx-01/02, win-01/02) | **2** (lnx-01, win-01) |
| Policy | PLAN sprint, Deny Rule, Selective/Full, Map, policy tickets | **None.** Idle and Visibility Only only |
| Case notes | Support Pages tab + Check my fix | Learner's own notes document; `scenario check` in CloudCLI |
| Simulated datacenter | Project Crystal | Project Crystal (unchanged; its policies switched off at boot) |
| Tickets | INC-1001 + INC-2001..2007 | INC-1001 + INC-2001..2005 |
| Setup script | 1,468 lines | 1,011 lines |

## What learners see

One page (`01-lab`), then `02-close-lab`.

**Day 1 (guided):**
1. Meet Illumio: PCE, Console, VEN, workload, modes, offline timer
2. Pair the Windows VEN (labels, pairing profile in Idle)
3. Pair the Linux VEN: it fails (INC-1001, missing library + dnf exclude), read the install log, fix
4. Is the VEN healthy? Visibility Only, workload page, `check-setup`, VEN CLI on both OSes
5. Evidence and CASE: logs, support report, VEN Support Bundles, case types, write up INC-1001,
   then Policy Check and a HAR file (Chrome and Firefox)
6. Break it yourself on win-01: DNS failure, stopped VEN

**Day 2 (tickets with CASE):**
1. Set up again (pair both, `check-setup`), the three steps a VEN needs, SSH from CloudCLI
2. INC-2001 lnx-01 blackhole routes + INC-2002 win-01 network outage (Console-only timeline)
3. INC-2003 lnx-01 wrong clock / certificate, INC-2004 lnx-01 VEN stopped + disabled
4. INC-2005 lnx-01 layered case (unpaired, blackhole, appstream off / bind-utils removed)

Tabs: **Illumio**, **lnx-01**, **win-01**, **CloudCLI**.

## If the course becomes a single 4 hours

Day 1 Parts 1-5 as they are (about 2 h 45), then Day 2 Part 3's **INC-2004** (stopped VEN) and
Part 2's **INC-2001** (blackhole routes) on the same lab, without re-pairing. Drop Day 1 Part 6
(it overlaps INC-2004) and INC-2005.

## CloudCLI commands

- `check-setup`: both VMs paired, Online, labelled `support` / `Production` / `lab`, Visibility Only
- `scenario list | start <name> | check <name> | reset <name>`: `install`, `T1`-`T5`
- `vm-ssh-test`, `check-pce-api`, `check-api-keys`, `close-lab`, `lab-progress`

## Checking how far someone got

```
./progress-report.sh                  # every session in the last 24 hours
./progress-report.sh 72h              # the last 72 hours
./progress-report.sh 24h <session>    # one session (Session ID in Instruqt)
```

## Status

Draft. Not pushed to Instruqt yet, and not tested on a live lab.
