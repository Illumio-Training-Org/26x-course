# L1-L2-V2 - `! 26.x L1-L2 V2`

The L1/L2 support class lab, **Illumio Support Readiness for Partners**. I built it on 2026-12-21 as a
simpler, smaller version of `! 26.x L1-L2` (`../L1-L2`, frozen). Two VMs: `linux-vm` (Web, Rocky 9) and
`windows-vm` (DB, Windows Server). Crystal supplies the simulated datacenter. The labs follow the "L1 L2"
tab of `26.x Structure.xlsx`, named from its **Block** column. The explanations are in the slides, so
the lab text is kept to the steps.

## Lab layout

Two Instruqt challenges (Nathan, 2026-12-21): **Illumio L1/L2 Lab**, one page with a section per block (Evidence Collection split out of VEN Troubleshooting, Nathan 12-21), and
**Close Lab**. The sections:

| # | Section | What learners do | Ticket |
|---|---|---|---|
| 1 | L1 - PLAN Sprint | Profile `VEN Pairing` (labels iah | Production | ordering, new label iah), pair Windows + Linux, Roles Web/db by editing the workloads, `Support-Lab-Policy` Deny Rules (Any → All Workloads + reversed, telnet/netbios/vnc), Selective | |
| 2 | L1 - Workloads and VEN States | Console check (Connectivity, Enforcement, Policy Sync), 443 checks (certificate checks moved to L2 12-22) | |
| 3 | L1 - VEN Troubleshooting | VEN CLI checks, support report (tamper step removed 12-21) | |
| 4 | L2 - PLAN Sprint | `scenario start install` BEFORE pairing; profile; windows-vm pairs; linux-vm install FAILS; CASE walkthrough + fix; finish L1 steps 4-7, `check-baseline` (12-22). T1 / Full on windows-vm removed (T1 script kept, unlisted) | INC-1001 `install` |
| 5 | L2 - Logs & Support Reports | Analyse a new support report (WARN/ERROR in agentmgr.log + platform.log) | - |
| 6 | L2 - VEN Troubleshooting | 5 issues, each test → break → find → fix → test → check: DNS (windows-vm hosts file), Network (blackhole routes), Certificate (OS blocklist), Clock, VEN stopped (12-22) | `dns`, `routes`, `cert`, `clock`, `stopped` |
| 7 | L2 - Evidence Collection (CASE) - TBC | Policy Check + HAR file (the failed install moved to L2 PLAN Sprint 12-22) | |

Day 2 runs on a fresh lab: learners scroll down to L2 - PLAN Sprint. **Close Lab** (2nd challenge) = `close-lab`, YES, Check.

## CloudCLI commands

- `check-baseline`: linux-vm (Web) + windows-vm (db) labelled, Selective or Full, Deny Rule for RDP to Role db provisioned
- `scenario list | start | check | reset <name>`: `install`, `T1`-`T4`
- `vm-ssh-test`, `check-pce-api`, `check-api-keys`, `close-lab`, `lab-progress`, `l1l2-api lab-access`

## Checking how far someone got

```
./progress-report.sh                  # every session in the last 24 hours
./progress-report.sh 72h              # the last 72 hours
./progress-report.sh 24h <session>    # one session (Session ID in Instruqt)
```

## Status

Pushed to Instruqt (`8shiw5fxw5rl`). Not tested on a live lab yet.
