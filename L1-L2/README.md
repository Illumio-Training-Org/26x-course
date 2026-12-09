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

Tabs: **Illumio** (the Console link page), **lnx-01**, **win-01**, **lnx-02**, **win-02** and **CloudCLI**.

## CloudCLI commands

- `check-baseline` checks the L1 PLAN build: lnx-01 (Web) and win-01 (DB) paired and
  labelled, lnx-01 in Selective, and a Deny Rule in `Support-Lab-Policy`.
- `scenario list | start <name> | check <name> | reset <name>` handles the support-ticket faults
  (`install`, `T1`-`T6`). The table is in `CLAUDE.md`.
- `vm-ssh-test` checks that CloudCLI can reach all four VMs over SSH.
- `/root/case-template.md` is the CASE write-up learners copy for each ticket.
- `check-pce-api`, `check-api-keys` and `close-lab` work as in the 26.x Lab.

## Status

This is the first draft, built but not yet booted. The open checks for the first boot are
listed in `CLAUDE.md`.
