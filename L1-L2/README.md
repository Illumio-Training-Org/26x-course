# L1-L2 - `! 26.x L1-L2`

The lab for the L1/L2 support class, **Illumio Support Readiness for Partners**:
4 hours of L1 on Day 1 and 4 hours of L2 on Day 2. I built it on 2026-12-09 from a copy of
`../Course Lab`. It keeps the magic link, the service-account key and Project Crystal, but
drops AWS and Kubernetes, and it has four VMs instead of two: `lnx-01`, `lnx-02`, `win-01`
and `win-02`.

## What learners see

| Folder | Title | What happens |
|---|---|---|
| `01-lab` | Illumio L1/L2 Lab | One page. It opens with **🔑 Console** and **🧭 How this lab works**, followed by **L1 Parts 1-5** (PLAN sprint, VEN states, troubleshooting and tampering, a failed-install CASE exercise, then "break it yourself") and **L2 Parts 1-5** (Full enforcement and labels, VEN-to-PCE communication, logs and support reports, policy troubleshooting, then a complete case). **🛠️ Advanced** is at the bottom. |
| `02-close-lab` | Close Lab | Same as the 26.x Lab: run `close-lab`, type YES, then click Check. |

Tabs: **Illumio** (the Console link page), **Support Pages** (tickets, case notes and **Check my fix**), **lnx-01**, **win-01**, **lnx-02**, **win-02** and **CloudCLI**.

## CloudCLI commands

- `check-baseline` checks the L1 PLAN build: lnx-01 (Web) and win-01 (DB) paired, labelled and
  in Selective or Full, and an enabled RDP Deny Rule in `Support-Lab-Policy`. `check-baseline l2` also
  checks that lnx-02 and win-02 are paired and in Visibility Only.
- `scenario list | start <name> | check <name> | reset <name>` handles the support-ticket faults
  (`install`, `T1`-`T7`). The table is in `CLAUDE.md`.
- `vm-ssh-test` checks that CloudCLI can reach all four VMs over SSH.
- `check-pce-api`, `check-api-keys` and `close-lab` work as in the 26.x Lab.

## Status

Tested on fresh labs on 2026-12-15: INC-1001 and INC-2001 to INC-2007 all pass **Check my fix**.
Test results and open items are in `CLAUDE.md`.

## Checking how far someone got

When a lab shuts down it writes a short progress summary to the Instruqt track log. I read it on my Mac with:

```
./progress-report.sh                  # every session in the last 24 hours
./progress-report.sh 72h              # the last 72 hours
./progress-report.sh 24h <session>    # one session (Session ID in Instruqt)
```

It shows the baseline checks, each ticket and the state of the four VMs. It never includes the case notes. To see it while a lab is running, type `lab-progress` in CloudCLI.
